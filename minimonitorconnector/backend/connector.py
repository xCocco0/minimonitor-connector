"""
@file connector.py

@brief Serial and HTTP connection logic

Handles serial sessions and handles data transmissions through serial or HTTP.

Copyright 2025 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

import serial
from serial.tools.list_ports import comports
import requests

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
        self.write_mutex = QReadWriteLock()

    def write(self, *a, **b):
        self.write_mutex.lockForWrite()
        super().write(*a, **b)
        self.write_mutex.unlock()

    def read(self, *a, **b):
        self.write_mutex.lockForRead()
        super().write(*a, **b)
        self.write_mutex.unlock()

iterations = 0

class Worker(QRunnable): 

    class __connection(QObject):
        sensors_read = Signal(str)

    sensorset = sensor.SensorSet()

    def __init__(self, mode, target, ser):
        super().__init__()
        self.mode = mode
        self.target = target
        self.connection = self.__connection()
        self.serial = ser

    def run(self):
        global iterations
        v = self.__read_sensors()

        self.connection.sensors_read.emit(""
            +"<b>CPU Load</b> %.1f%%<br>"         % (v["cpu_load"])
            +"<b>CPU Temperature</b> %.1f C<br>"  % (v["cpu_temp"])
            +"<b>DRAM Used</b> %.1f GB<br>"       % (v["dram_used"])
            +"<b>DRAM Free</b> %.1f GB<br>"       % (v["dram_free"])
            +"<b>GPU Load</b> %.1f%%<br>"         % (v["gpu_load"])
            +"<b>GPU Temperature</b> %.1f C<br>"  % (v["gpu_temp"])
            #+"<b>GPU Memory used</b> %.1f GB<br>" % (v["gpu_mem_used"])
            #+"<b>GPU Memory Total</b> %.1f GB<br>"% (v["gpu_mem_total"])
            +"<b>FPS</b> %d<br>"                  % (v["fps"])
        )

        if self.mode == MODE_SERIAL:

            cmd = b"\nset_sensor_all %u %u %u %u %u %u\n" % (
                    round(v["cpu_load"]),
                    round(v["cpu_temp"]),
                    round(v["gpu_load"]),
                    round(v["gpu_temp"]),
                    max(0, v["fps"]),
                    v["dram_used"]*1024,
            )
            
            if iterations % settings.settings["general/skiptotaldram"] == 0:
                cmd += b"set_sensor total_dram %u\n" % (1024*(v["dram_used"] + v["dram_free"]))
            self.__send_data_serial(cmd)

        elif self.mode == MODE_HTTP:

            uri = b"/set_sensor?cpu_load=%d&cpu_temp=%u&gpu_load=%u&gpu_temp=%u&fps=%u&used_dram=%u" % (
                    round(v["cpu_load"]),
                    round(v["cpu_temp"]),
                    round(v["gpu_load"]),
                    round(v["gpu_temp"]),
                    max(0, v["fps"]),
                    v["dram_used"]*1024,
            )

            if iterations % settings.settings["general/skiptotaldram"] == 0:
                uri += b"&total_dram=%u" % (1024*(v["dram_used"] + v["dram_free"]))
            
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
        logger.debug("http sending: %s%s", self.target, value.decode())
        try:
            requests.get(self.target + value.decode())
        except requests.exceptions.RequestException as e:
            logger.error("Error sending get request: %s", str(e))
            return

    def __send_data_serial(self, value):
        logger.debug("serial sending: %s", value)
        try:
            self.serial.write(value)
        except serial.SerialException as e:
            logger.error("Error writing to serial: %s", str(e))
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
                )
        if settings.settings["serial/rtscts"] == False:
            self.serial.rts = False
        self.sensorset = None
        self.iterations = 0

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

            if self.sensorset is None:
                self.sensorset = sensor.SensorSet()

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
        t = Worker(self.mode, self.target, self.serial)
        t.connection.sensors_read.connect(self.show_data)
        QThreadPool.globalInstance().start(t)

    def update_serial_config(self):
        
        if self.serial is None:
            return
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

    def __sendcmd(self, cmd):
        if settings.settings["mode"] != MODE_SERIAL:
            logger.info("Not in serial mode")
            return
        try:
            self.__serial_connect(settings.settings["port"])
        except (ValueError, serial.SerialException) as e:
            logger.error("Error connecting to serial: %s", str(e))
            return
        logger.debug("Sending command: %s", cmd)
        try:
            self.serial.write(cmd)
        except serial.SerialException as e:
            logger.error("Error writing to serial: %s", str(e))

        if self.mode != MODE_SERIAL:
            logger.info("Closing serial port")
            self.serial.close()

    def sendcmd_setwifi(self, ssid, psw):
        self.__sendcmd(b"\nset_wifi ssid %s\nset_wifi password %s\n" % (ssid.encode(), psw.encode()))
    def sendcmd_hostname(self, hostname):
        self.__sendcmd(b"\nhostname %s\n" % hostname.encode())
    def sendcmd_runsntp(self):
        self.__sendcmd(b"\nsntp_sync\n")
    def sendcmd_reboot(self):
        self.__sendcmd(b"\nreboot\n")

    def scan_devices(self):
        devs = []
        for c in comports():
            devs.append(c.device)
        return devs




