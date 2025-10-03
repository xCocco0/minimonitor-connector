"""
@file minimonitor.py

@brief Main class for creating the GUI

Copyright 2025 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

from minimonitorconnector.gui import mainform, wifiform, settingsform, aboutform
from minimonitorconnector.gui import settings
from minimonitorconnector.backend import connector

from PySide6.QtWidgets import QInputDialog

import logging
logger = logging.getLogger(__name__)

import re

class MiniMonitor(mainform.MainForm, connector.Connector):

    def __init__(self, hidden=False, address=None, port=None):
        mainform.MainForm.__init__(self)
        connector.Connector.__init__(self)

        self.setupUi()
        self.switch_ui_none()

        settings.fetch()

        if address is not None:
            settings.settings["address"] = address
            settings.settings["mode"] = connector.MODE_SERIAL
            settings.settings["sharingEnabled"] = True
        if port is not None:
            settings.settings["port"] = port
            settings.settings["mode"] = connector.MODE_HTTP
            settings.settings["sharingEnabled"] = True

        if settings.settings["mode"] == connector.MODE_SERIAL:
            self.serial_radio.setDown(True)
            self.serial_radio_clicked()
        elif settings.settings["mode"] == connector.MODE_HTTP:
            self.http_radio.setDown(True)
            self.http_radio_clicked()

        self.serial_combo.setEditText(settings.settings["port"])
        self.http_le.setText(settings.settings["address"])

        if hidden:
            #self.move(0,0)
            self.showMinimized()
            self.hide()
            self.sys_tray.show()

        if settings.settings["sharingEnabled"]:
            settings.settings["sharingEnabled"] = False
            self.handle_start()

    def actionany_trigger(self, act):
        if act in {self.actionsntp, self.actionsetwifi, self.actionreboot}:
            settings.settings["port"] = self.serial_combo.currentText().strip()
            self.statusbar.showMessage("Port: %s" % settings.settings["port"])

    def actionreboot_trigger(self):
        logger.debug("action reboot triggered")
        self.sendcmd_reboot()

    def actionstart_trigger(self):
        logger.debug("action start triggered")
        self.handle_start()

    def actionstop_trigger(self):
        logger.debug("action stop triggered")
        self.handle_stop()

    def actionsntp_trigger(self):
        logger.debug("action sntp triggered")
        self.sendcmd_runsntp()

    def actionsetwifi_trigger(self):
        logger.debug("action setwifi triggered")
        w = wifiform.WifiForm()
        if w.exec():
            logger.debug(w.ssid_le.text())
            logger.debug(w.password_le.text())
            self.sendcmd_setwifi(w.ssid_le.text(), w.password_le.text())

    def actionsettings_trigger(self):
        logger.debug("action settings triggered")
        w = settingsform.SettingsForm()
        w.exec()
        self.update_serial_config()

    def actionabout_trigger(self):
        logger.debug("action about triggered")
        w = aboutform.AboutForm()
        if w.exec():
            pass

    def actionhostname_trigger(self):
        logger.debug("action hostname triggered")
        hostname, ok = QInputDialog.getText(self, "Set hostname", "Hostname:", text = "minimonitor")
        if ok:
            self.sendcmd_hostname(hostname)

    def http_radio_clicked(self):
        logger.debug("http radio pressed")
        self.switch_ui_http()
        settings.settings["mode"] = connector.MODE_HTTP

    def serial_radio_clicked(self):
        logger.debug("serial radio pressed")
        self.switch_ui_serial()
        settings.settings["mode"] = connector.MODE_SERIAL
        available_ports = self.scan_devices()
        self.serial_combo.clear()
        self.serial_combo.addItems(available_ports)

    def serial_combo_activated(self):
        logger.debug("serial_combo (currentText=%s)", self.serial_combo.currentText())
        settings.settings["port"] = self.serial_combo.currentText().strip()

    def start_btn_clicked(self):
        logger.debug("start button pressed")
        self.handle_start()

    def stop_btn_clicked(self):
        logger.debug("stop button pressed")
        self.handle_stop()

    def closeEvent(self, e):
        logger.debug("window closed")
        settings.persist()
        self.handle_stop()
        e.accept()

    def show_data(self, text):
        self.output_te.setHtml(text)

    def __prefix_http(self, s):
        if not re.match("[a-zA-Z0-9]+://.*", s):
            return "http://" + s
        else:
            return s

    def handle_start(self):
        if settings.settings["sharingEnabled"]:
            self.stop()
        if settings.settings["mode"] == connector.MODE_SERIAL:
            port = self.serial_combo.currentText().strip()
            settings.settings["port"] = port
            if not self.start(connector.MODE_SERIAL, port):
                return
            self.statusbar.showMessage("Port: %s" % port)
        elif settings.settings["mode"] == connector.MODE_HTTP:
            address = self.__prefix_http(self.http_le.text().strip())
            settings.settings["address"] = address
            if not self.start(connector.MODE_HTTP, address):
                return
            self.statusbar.showMessage("Address: %s" % address)
        else:
            return None
        self.switch_ui_started()

    def handle_stop(self):
        self.stop()
        self.switch_ui_stopped()
        self.output_te.clear()
