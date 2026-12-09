"""
@file connector.py

@brief Serial and HTTP connection logic

Handles serial sessions and handles data transmissions through serial or HTTP.

Copyright 2026 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

import serial
from serial.tools.list_ports import comports
import requests
import time
import re

from PySide6.QtCore import QReadWriteLock, QRunnable, QObject, QTimer, QThreadPool, Signal

from minimonitorconnector.gui import settings
from minimonitorconnector.backend import sensor

import logging
logger = logging.getLogger(__name__)

MODE_NONE = 0
MODE_SERIAL = 1
MODE_HTTP = 2

class ThreadSafeSerial(serial.Serial):
    def __init__(self, *a, **b):
        serial.Serial.__init__(self, *a, **b)
        self.mutex = QReadWriteLock()

    def write(self, *a, **b):
        self.mutex.lockForWrite()
        super().write(*a, **b)
        self.mutex.unlock()

    def read(self, *a, **b):
        self.mutex.lockForRead()
        ret = super().read(*a, **b)
        self.mutex.unlock()
        return ret
    
    def write_and_read(self, cmd, wait_time):
        self.mutex.lockForWrite()
        super().read(self.in_waiting)
        super().write(cmd)
        time.sleep(wait_time)
        ret = super().read(self.in_waiting)
        self.mutex.unlock()
        return ret


iterations = 0

class Worker(QRunnable): 

    class __connection(QObject):
        sensors_read = Signal(str)

    #sensorset = sensor.SensorSet()

    def __init__(self, mode, target, ser, sensorset):
        super().__init__()
        self.mode = mode
        self.target = target
        self.connection = self.__connection()
        self.serial = ser
        self.sensorset = sensorset

    def run(self):
        global iterations
        v = self.__read_sensors()

        self.connection.sensors_read.emit("<br>".join(f"<b>{a}</b>: {round(b, 3)}" for a, b in v.items()))

        if self.mode == MODE_SERIAL:

            cmd = b""
            for index, mconf in enumerate(settings.settings["sensor_config"]):
                cmd += b"\nsetsensor %d" % index
                try:
                    if not mconf["enabled"]:
                        continue
                except KeyError as e:
                    logger.error(f"Bad config: {mconf}")
                    continue
                for stype in ["sensor1", "sensor2", "sensorP"]:
                    try:
                        if mconf[stype]["enabled"]:
                            s = mconf[stype]["name"]
                            if "decimals" in mconf[stype]:
                                prescaler = 10**mconf[stype]["decimals"]
                            else:
                                prescaler = 1
                            cmd += b" %d" % int(self.sensorset.get(s)*prescaler)
                            continue
                    except KeyError as e:
                        logger.warn(f"Cannot parse config entry {str(e)}: {mconf}")
                    cmd += b" 0"
            cmd += b"\n"
            self.__send_data_serial(cmd)

        elif self.mode == MODE_HTTP:

            
            for index, mconf in enumerate(settings.settings["sensor_config"]):
                try:
                    if not mconf["enabled"]:
                        continue
                except KeyError as e:
                    logger.error(f"Bad config: {mconf}")
                    continue
                uri = "/setsensor?i=%d" % index
                for stype, qkey in zip(["sensor1", "sensor2", "sensorP"], ["v1","v2","vP"]):
                    try:
                        if mconf[stype]["enabled"]:
                            s = mconf[stype]["name"]
                            if "decimals" in mconf[stype]:
                                prescaler = 10**mconf[stype]["decimals"]
                            else:
                                prescaler = 1
                            uri += "&%s=%d" % (qkey,int(self.sensorset.get(s)*prescaler))
                    except KeyError as e:
                        logger.warn(f"Cannot parse config entry {str(e)}: {mconf}")
                try:
                    self.__send_data_http(uri)
                except Exception as e:
                    logger.error("Error sending data with HTTP: %s", str(e))
                    #self.show_data("Could not send HTTP request.")

        iterations += 1

    def __read_sensors(self):
        v = self.sensorset.update()
        for k in v.keys():
            if v[k] is None:
                v[k] = 0
        return v
    
    def __send_data_http(self, value):
        logger.debug("http sending: %s%s", self.target, str(value))
        try:
            requests.get(self.target + str(value))
        except requests.exceptions.RequestException as e:
            logger.error("Error sending get request: %s", str(e))
            return

    def __send_data_serial(self, value):
        logger.debug("serial sending: %s", value)
        if not self.serial.is_open:
            logger.error("Serial port is not open")
            return
        try:
            # force driver update on Windows
            # this avoids deadlocks when device is disconnected
            _ = self.serial.in_waiting

            self.serial.write(value)
        except serial.SerialException as e:
            logger.error("Error writing to serial: %s", str(e))
            self.serial.cancel_write()
            return

class Connector(object):
    
    def __init__(self):
        self.worker = QTimer()
        self.worker.timeout.connect(self.__work)
        self.serial = ThreadSafeSerial(
                port=None,
                baudrate=settings.settings["serial/baudrate"],
                bytesize=settings.settings["serial/bytesize"],
                stopbits=settings.settings["serial/stopbits"],
                parity=settings.settings["serial/parity"],
                rtscts=settings.settings["serial/rtscts"],
                dsrdtr=settings.settings["serial/dsrdtr"],
                write_timeout=settings.settings["general/period"]/1000,
                #timeout=1
                )
        if settings.settings["serial/rtscts"] == False:
            self.serial.rts = False
        self.iterations = 0
        self.sensorset = sensor.SensorSet()
        self.mode = None

    def start(self, mode, target):
        
        if not settings.settings["sharingEnabled"]:

            if mode == MODE_SERIAL:
                try:
                    self.__serial_connect(target)
                except (ValueError, serial.SerialException) as e:
                    logger.error("Error connecting to serial: %s", str(e))
                    self.show_data("Could not open serial port <i>%s</i>." % target)
                    return False

            elif mode == MODE_HTTP:
                # no particular configuration
                pass
            else:
                return False

            # we need to buffer them so if the settings change the background thread
            # should continue in the same mode until we call start again
            self.mode = mode
            self.target = target
            
            #self.running.set()
            #self.worker.start()
            self.worker.start(settings.settings["general/period"])

            settings.settings["sharingEnabled"] = True

            logger.info("Starting: mode=%d, target=%s", self.mode, self.target)

            return True

        else:

            logger.info("Already started")

            return False
    
    def stop(self):
        if settings.settings["sharingEnabled"]:
            self.worker.stop()
            settings.settings["sharingEnabled"] = False

            if self.mode == MODE_SERIAL:
                if self.serial.is_open:
                    logger.info("Closing serial port")
                    self.serial.close()
            elif self.mode == MODE_HTTP:
                pass
    
            QThreadPool.globalInstance().waitForDone()
            logger.info("Stopping")
        else:
            logger.info("Already stopped")
        
    def __work(self):
        t = Worker(self.mode, self.target, self.serial, self.sensorset)
        t.connection.sensors_read.connect(self.show_data)
        QThreadPool.globalInstance().start(t)

    def update_serial_config(self):
        
        if self.serial is None:
            return
        try:
            if self.serial.baudrate != settings.settings["serial/baudrate"]:
                logger.info("Changing serial baudrate to %s", settings.settings["serial/baudrate"])
                self.serial.baudrate = settings.settings["serial/baudrate"]
            if self.serial.bytesize != settings.settings["serial/bytesize"]:
                logger.info("Changing serial bytesize to %s", settings.settings["serial/bytesize"])
                self.serial.bytesize = settings.settings["serial/bytesize"]
            if self.serial.stopbits != settings.settings["serial/stopbits"]:
                logger.info("Changing serial stopbits to %s", settings.settings["serial/stopbits"])
                self.serial.stopbits = settings.settings["serial/stopbits"]
            if self.serial.parity != settings.settings["serial/parity"]:
                logger.info("Changing serial parity to %s", settings.settings["serial/parity"])
                self.serial.parity = settings.settings["serial/parity"]
            if self.serial.rtscts != settings.settings["serial/rtscts"]:
                logger.info("Changing serial rtscts to %s", settings.settings["serial/rtscts"])
                self.serial.rtscts = settings.settings["serial/rtscts"]
            if self.serial.dsrdtr != settings.settings["serial/dsrdtr"]:
                logger.info("Changing serial dsrdtr to %s", settings.settings["serial/dsrdtr"])
                self.serial.dsrdtr = settings.settings["serial/dsrdtr"]
            if self.serial.write_timeout != settings.settings["general/period"]/1000:
                logger.info("Changing serial write timeout to %s", settings.settings["general/period"]/1000)
                self.serial.write_timeout = settings.settings["general/period"]/1000
        except serial.SerialException as e:
            logger.error("Error writing to serial: %s", str(e))
        
    def __serial_connect(self, port):
        logger.debug("connecting to serial port %s", port)
        if self.serial.is_open:
            if self.serial.port != port:
                logger.info("Changing serial port to %s", port)
                self.serial.port = port # this will automatically close/reopen the serial
            self.update_serial_config()
        else:
            self.serial.port = port
            self.serial.open()
            logger.info("Opening serial port %s", port)

    def show_data(self):
        # override me
        pass

    def __sendcmd(self, cmd, wait_time=0):
        ret = None
        if settings.settings["mode"] != MODE_SERIAL:
            logger.info("Not in serial mode")
            return None
        try:
            self.__serial_connect(settings.settings["port"])
        except (ValueError, serial.SerialException) as e:
            logger.error("Error connecting to serial: %s", str(e))
            self.show_data("Could not open serial port <i>%s</i>." % settings.settings["port"])
            return None
        logger.debug("Sending command: %s", cmd)
        try:
            ret = self.serial.write_and_read(cmd + b'\n', wait_time)
            if len(ret) > 0:
                # format: "...cmd\nOUTPUT\nOF\nTHE\nCOMMAND\nminimonitor>"
                # strip command echo at beginning and hostname at the end (note: hostname may vary)
                ret = ret[len(cmd) + ret.index(cmd.strip()): ret.rindex(b"\n")].strip()
                # remove the ESP_LOGx prints
                ret = re.sub(b"^[DIWE] .+:.*\n", b"", ret, re.MULTILINE)
        except serial.SerialException as e:
            logger.error("Error writing to serial: %s", str(e))
        except ValueError as e:
            if wait_time > 0:
                # we only care about formatting output if wait_time is > 0
                logger.error("Error parsing output: %s", str(e))

        if self.mode != MODE_SERIAL:
            logger.info("Closing serial port")
            self.serial.close()
        
        return ret

    def sendcmd_setwifi(self, ssid, psw):
        self.__sendcmd(b"setwifi -s %s ssid -p %s" % (ssid.encode(), psw.encode()))
    def sendcmd_hostname(self, hostname):
        self.__sendcmd(b"hostname %s" % hostname.encode())
    def sendcmd_runsntp(self):
        self.__sendcmd(b"sntpsync")
    def sendcmd_reboot(self):
        self.__sendcmd(b"reboot")
    def sendcmd_sensorconfig(self, index, p):
        cmd = "sensorconfig %d" % index
        #  [-pw] <index> <label> [<format string>] [-M <int>] [-t <int>] [-c <int>]... [-s <int>] [-s <int>]

        activ_tres = None
        ws = 0
        mult = 1
        cs = 0
        if "enabled" in p:
            if p["enabled"]:
                if "meter_label" in p:
                    cmd += " \"%s\"" % p["meter_label"]
                if "format" in p:
                    cmd += " \"%s\"" % p["format"]
                if "weak" in p:
                    if p["weak"]:
                        cmd += " -w"
                if "wake_sensor" in p:
                    cmd += " -W %d" % p["wake_sensor"]
                    ws = p["wake_sensor"]
                if "sensorP" in p:
                    ps = p["sensorP"]
                    if "enabled" in ps:
                        if ps["enabled"]:
                            cmd += " -p"
                            if "panel_format" in p: # this is in p, not ps
                                cmd += " -F \"%s\"" % p["panel_format"]
                            if "treshold" in ps:
                                cmd += " -S %d" % ps["treshold"]
                                if ws == 2:
                                    activ_tres = ps["treshold"]
                if "sensor1" in p:
                    ps = p["sensor1"]     
                    if "decimals" in ps:
                        cmd += " -d %d" % ps["decimals"]
                        mult = 10**ps["decimals"]
                    if "max" in ps:
                        cmd += " -M %d" % (ps["max"]*mult)
                    if "treshold" in ps and ws == 0:
                        activ_tres = ps["treshold"]*mult
                if "sensor2" in p:
                    ps = p["sensor2"]
                    if "enabled" in ps:
                        if p["enabled"] and "treshold" in ps and ws == 1:
                            activ_tres = ps["treshold"]
                if activ_tres is not None:
                    cmd += " -a %d" % activ_tres
                if "color_sensor" in p:
                    cmd += " -C %d" % p["color_sensor"]
                    cs = p["color_sensor"]
                if "color_treshold" in p:
                    cmd += "".join(" -s %d" % (t*(mult if cs == 0 else 1)) for t in p["color_treshold"])
                if "timeout" in p:
                    cmd += " -t %d" % p["timeout"]
                if "color" in p:
                    cmd += " -c " + " -c ".join("%#08x" % c for c in p["color"])

        self.__sendcmd(cmd.encode(), 0.1)

    def sendcmd_hidconfig(self, index, p = {}, remove=False):
        cmd = "hidconfig"

        if remove:
            cmd += " remove %d" % index
            return self.__sendcmd(cmd.encode(), 0.1)
        
        if "type" in p:
            btype = p["type"]
        else:
            return None
        
        if btype == 0: # TODO: replace numerals
            if "bsingle" in p:
                cmd += " autoclick %d" % index
                ps = p["bsingle"]
                if "behaviour" in ps:
                    if ps["behaviour"] == 0:
                        cmd += " -1"
                    elif ps["behaviour"] == 1:
                        cmd += " -T"
                    elif ps["behaviour"] == 2:
                        cmd += " -H"
                if "macro" in ps:
                    cmd += " \"%s\"" % ps["macro"]
                if "icon_name" in ps:
                    if ps["icon_name"]:
                        cmd += " -i \"%s\"" % ps["icon_name"]
                if "period" in ps:
                    cmd += " -p %d" % ps["period"]
                if "jitter" in ps:
                    cmd += " -j %d" % ps["jitter"]

        elif btype == 1:
            cmd += " matrix %d" % index
            if "bmatrix" in p:
                ps = p["bmatrix"]
                if "macros" in ps:
                    cmd += "".join(" \"%s\"" % m for m in ps["macros"] if m)
                if "icons" in ps:
                    cmd += "".join(" -i \"%s\"" % ic for ic in ps["icons"] if ic)

        elif btype == 2:
            cmd += " touchpad %d" % index
            if "btouchpad" in p:
                ps = p["btouchpad"]
                if "x_sens" in ps:
                    cmd += " -x %d" % ps["x_sens"]
                if "y_sens" in ps:
                    cmd += " -y %d" % ps["y_sens"]

        self.__sendcmd(cmd.encode(), 0.1)


    def sendcmd_config(self, key, value):
        cmd = f"config {key} {value}"
        self.__sendcmd(cmd.encode())

    def sendcmd_config_list(self):
        cmd = "config -a"
        return self.__sendcmd(cmd.encode(), wait_time = 0.100)

    def sendcmd_info_icons(self):
        cmd = "info icons"
        return self.__sendcmd(cmd.encode(), wait_time = 1)

    def __sendhttp(self, uri, params=None):
        logger.debug("http sending: %s/%s", settings.settings["address"], uri)
        try:
            requests.get(settings.settings["address"] + "/" + uri, params=params)
        except requests.exceptions.RequestException as e:
            logger.error("Error sending get request: %s", str(e))
            return

    def sendhttp_sensorconfig(self, index, p):
        activ_tres = None
        ws = 0
        params = {"i": index}
        cs = 0
        if "enabled" in p:
            if p["enabled"]:
                if "meter_label" in p:
                    params["lbl"] = p["meter_label"]
                if "format" in p:
                    params["fmt"] = p["format"]
                if "weak" in p:
                    if p["weak"]:
                        params["weak"] = 1
                if "wake_sensor" in p:
                    params["ws"] = p["wake_sensor"]
                    ws = p["wake_sensor"]
                if "sensorP" in p:
                    ps = p["sensorP"]
                    if "enabled" in ps:
                        if ps["enabled"]:
                            params["panel"] = 1
                            if "panel_format" in p: # this is in p, not ps
                                params["pfmt"] = p["panel_format"]
                            if "treshold" in ps:
                                params["ps"] = ps["treshold"]
                                if ws == 2:
                                    activ_tres = ps["treshold"]
                if "sensor1" in p:
                    ps = p["sensor1"]
                    if "decimals" in ps:
                        params["d"] = ps["decimals"]
                        mult = 10**ps["decimals"]
                    if "treshold" in ps and ws == 0:
                        activ_tres = ps["treshold"]*mult
                    if "max" in ps:
                        params["max"] = ps["max"]*mult
                if "sensor2" in p:
                    ps = p["sensor2"]
                    if "enabled" in ps:
                        if p["enabled"] and "treshold" in ps and ws == 1:
                            activ_tres = ps["treshold"]
                if activ_tres is not None:
                    params["a"] = activ_tres
                if "color_sensor" in p:
                    params["cs"] = p["color_sensor"]
                    cs = p["color_sensor"]
                if "color_treshold" in p:
                    for i,c in enumerate(p["color_treshold"]):
                        params["s%d" % i] = c * (mult if cs == 0 else 1)
                if "timeout" in p:
                    params["t"] = p["timeout"]
                if "color" in p:
                    for i,c in enumerate(p["color"]):
                        params["c%d" % i] = "%#x" % c

        self.__sendhttp("sensorconfig", params=params)

    def scan_devices(self):
        devs = []
        for c in comports():
            devs.append(c.device)
        return devs




