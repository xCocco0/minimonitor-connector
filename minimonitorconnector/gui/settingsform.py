"""
@file settingsform.py

@brief Complete Qt designer generated class for the settings form

Copyright 2025 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QDialog, QDialogButtonBox, QMessageBox

from minimonitorconnector.gui import __settingsform_base as settingsform_base
from minimonitorconnector.gui import settings
from minimonitorconnector.res import icons

import logging
logger = logging.getLogger(__name__)

class SettingsForm(QDialog, settingsform_base.Ui_SettingsForm):

    def __init__(self):
        super().__init__()
        self.setupUi()

    def setupUi(self):
        super().setupUi(self)

        icon = QIcon(icons.ICON_APP)
        self.setWindowIcon(icon)

        btn = self.bottom_btnbox.button(QDialogButtonBox.StandardButton.RestoreDefaults)
        btn.clicked.connect(self.defaults_btn_clicked)

        btn = self.bottom_btnbox.button(QDialogButtonBox.StandardButton.Save)
        btn.clicked.connect(self.save_btn_clicked)

        btn = self.bottom_btnbox.button(QDialogButtonBox.StandardButton.Discard)
        btn.clicked.connect(self.discard_btn_clicked)

        self.baudrate_combo.addItems(["4800", "9600", "19200", "38400", "57600", "115200", "230400", "460800", "921600"])
        self.databits_combo.addItems(settings.str_to_settings_dict["serial/bytesize"].keys())
        self.stopbits_combo.addItems(settings.str_to_settings_dict["serial/stopbits"].keys())
        self.parity_combo.addItems(settings.str_to_settings_dict["serial/parity"].keys())
        
        self.update_ui_with_settings(settings.settings)

    ### button actions ###

    def defaults_btn_clicked(self):
        logger.debug("restore defaults button pressed")
        self.update_ui_with_settings(settings.settings_defaults)

    def save_btn_clicked(self):
        logger.debug("save button pressed")
        logger.debug("period = %s", self.period_le.text())
        logger.debug("dramskip = %d", self.dramskip_spin.value())
        logger.debug("baudrate = %s", self.baudrate_combo.currentText())
        logger.debug("databits = %s", self.databits_combo.currentText())
        logger.debug("stopbits = %s", self.stopbits_combo.currentText())
        logger.debug("parity = %s", self.parity_combo.currentText())
        logger.debug("rtscts = %d", self.rtscts_check.checkState() == Qt.Checked)
        logger.debug("dsrdtr = %d", self.dsrdtr_check.checkState() == Qt.Checked)

        s = dict(settings.settings)
        try:
            s["general/period"] = settings.str_to_settings("general/period",
                    self.period_le.text())
            s["general/skiptotaldram"] = (
                    self.dramskip_spin.value())
            s["serial/baudrate"] = settings.str_to_settings("serial/baudrate",
                    self.baudrate_combo.currentText())
            s["serial/bytesize"] = settings.str_to_settings("serial/bytesize",
                    self.databits_combo.currentText())
            s["serial/stopbits"] = settings.str_to_settings("serial/stopbits",
                    self.stopbits_combo.currentText())
            s["serial/parity"] = settings.str_to_settings("serial/parity",
                    self.parity_combo.currentText())
            s["serial/rtscts"] = (
                    self.rtscts_check.checkState() == Qt.Checked)
            s["serial/dsrdtr"] = (
                    self.dsrdtr_check.checkState() == Qt.Checked)
        except ValueError as e:
            logging.error(str(e))
            QMessageBox.critical(self,
                    "Error",
                    "An error occured while parsing the settings.<br>" +
                    "<table><tbody><tr><td><code>%s</code></td></tr></tbody></table>" % str(e),
                    buttons=QMessageBox.Ok, defaultButton=QMessageBox.Ok)
            return
        settings.settings = s
        self.accept()

    def discard_btn_clicked(self):
        logger.debug("discard button pressed")
        self.reject()

    ### other ###

    def update_ui_with_settings(self, s):
        self.period_le.setText(
                settings.settings_to_str("general/period", s["general/period"]))
        self.dramskip_spin.setValue(s["general/skiptotaldram"])
        self.baudrate_combo.setEditText(
                settings.settings_to_str("serial/baudrate", s["serial/baudrate"]))
        self.databits_combo.setCurrentText(
                settings.settings_to_str("serial/bytesize", s["serial/bytesize"]))
        self.stopbits_combo.setCurrentText(
                settings.settings_to_str("serial/stopbits", s["serial/stopbits"]))
        self.parity_combo.setCurrentText(
                settings.settings_to_str("serial/parity", s["serial/parity"]))
        self.rtscts_check.setCheckState(
                Qt.Checked if s["serial/rtscts"] else Qt.Unchecked)
        self.dsrdtr_check.setCheckState(
                Qt.Checked if s["serial/dsrdtr"] else Qt.Unchecked)




















