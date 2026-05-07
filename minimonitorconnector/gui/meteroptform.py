"""
@file meteroptform.py

@brief Complete Qt designer generated class for the WiFi form

Copyright 2026 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

from PySide6.QtGui import QBrush, QColor, QIcon, QPalette
from PySide6.QtWidgets import QDialog, QFileDialog

from minimonitorconnector.gui import __meteroptform_base as meteroptform_base
from minimonitorconnector.res import icons
import json

import logging
logger = logging.getLogger(__name__)

class MeterOptForm(QDialog, meteroptform_base.Ui_MeterOptions):

    def __init__(self, sensor_list):
        super().__init__()
        self.sensor_list = sensor_list
        self.setupUi()

    def setupUi(self):
        super().setupUi(self)

        icon = QIcon(icons.ICON_APP)
        self.setWindowIcon(icon)

        # btn = self.dialog_btnbox.button(QDialogButtonBox.StandardButton.Save)
        # btn.clicked.connect(self.save_btn_clicked)

        # btn = self.dialog_btnbox.button(QDialogButtonBox.StandardButton.Discard)
        # btn.clicked.connect(self.discard_btn_clicked)

        # TODO: restore Save and Discard buttons

        self.save_btn.clicked.connect(self.save_btn_clicked)
        self.defaults_btn.clicked.connect(self.restoredefaults_btn_clicked)
        self.export_btn.pressed.connect(self.export_btn_pressed)
        self.import_btn.pressed.connect(self.import_btn_pressed)

        #self.sensorP_group.toggled.connect(self.panel_check_toggled)
        self.colortreshold1_spin.valueChanged.connect(self.colortreshold1_spin_changed_value)
        self.colortreshold2_spin.valueChanged.connect(self.colortreshold2_spin_changed_value)
        self.color0_spin.valueChanged.connect(lambda v: self.color_spin_change_color(self.color0_spin, v))
        self.color1_spin.valueChanged.connect(lambda v: self.color_spin_change_color(self.color1_spin, v))
        self.color2_spin.valueChanged.connect(lambda v: self.color_spin_change_color(self.color2_spin, v))

        self.sensorwake_combo.addItems(["Primary sensor", "Secondary sensor", "Panel sensor"])
        self.sensorcolor_combo.addItems(["Primary sensor", "Secondary sensor", "Panel sensor"])
        self.sensor1_combo.addItems(self.sensor_list)
        self.sensor2_combo.addItems(self.sensor_list)
        self.panelsensor_combo.addItems(self.sensor_list)

        self.restore_defaults()

    def __palette_from_hex(self, hex):

        r,g,b = ((hex >> 16) & 0xff ,(hex >> 8) & 0xff, hex & 0xff)

        palette = QPalette()
        if (r+g*1.5+b)/3 < 128: # dark color
            brush = QBrush(QColor(255, 255, 255, 255))
        else:
            brush = QBrush(QColor(0, 0, 0, 255))

        brush1 = QBrush(QColor(r, g, b, 255))

        palette.setBrush(QPalette.Text, brush)
        palette.setBrush(QPalette.ButtonText, brush)
        palette.setBrush(QPalette.WindowText, brush)
        palette.setBrush(QPalette.Base, brush1)
        palette.setBrush(QPalette.Window, brush1)
        palette.setBrush(QPalette.Button, brush1)
        return palette

    def color_spin_change_color(self, object, color):
        object.setPalette(self.__palette_from_hex(color))

    def export_btn_pressed(self):
        filename, _ = QFileDialog.getSaveFileName(self, filter="JSON (*.json)")
        if filename:
            logger.info("Saving config to %s" % filename)
            with open(filename, "w") as f:
                json.dump(self.get_config_as_dict(), f, indent=4)

    def import_btn_pressed(self):
        filename, _ = QFileDialog.getOpenFileName(self, filter="JSON (*.json)")
        if filename:
            logger.info("Reading config from %s" % filename)
            with open(filename, "r") as f:
                mconf = json.load(f)
                try:
                    self.set_config_from_dict(mconf)
                except KeyError as e:
                    logger.warn("Config is incomplete: key '%s' is missing" % str(e))

    def restore_defaults(self):
        self.weak_check.setChecked(False)
        self.format_le.setText("%d")
        self.meterlabel_le.setText("")
        self.panelformat_le.setText("%d")
        self.timeout_spin.setValue(5000)  
        self.color0_spin.setValue(0xB1DDF1)
        self.color0_spin.valueChanged.emit(0xB1DDF1)
        self.color1_spin.setValue(0xE5E17C)
        self.color1_spin.valueChanged.emit(0xE5E17C)
        self.color2_spin.setValue(0xE85D75)
        self.color2_spin.valueChanged.emit(0xE85D75)
        self.sensor1_combo.setCurrentIndex(0)
        self.maxval_spin.setValue(100)
        self.decimals_spin.setValue(0)
        self.sensor1tresholdA_spin.setValue(20)
        self.colortreshold1_spin.setValue(70)
        self.colortreshold1_spin.valueChanged.emit(70)
        self.colortreshold2_spin.setValue(90)
        self.colortreshold1_spin.valueChanged.emit(90)
        self.sensor2_group.setChecked(False)
        self.sensor2tresholdA_spin.setValue(20)
        self.sensor2_combo.setCurrentIndex(0)
        self.sensorP_group.setChecked(False)
        self.paneltresholdA_spin.setValue(1)
        self.panelsensor_combo.setCurrentIndex(0)
        self.sensorwake_combo.setCurrentIndex(0)
        self.sensorcolor_combo.setCurrentIndex(0)

    def panel_check_toggled(self, checked):
        self.panelsensor_combo.setEnabled(checked)
        self.panelsensor_lbl.setEnabled(checked)
        self.panelformat_lbl.setEnabled(checked)
        self.panelformat_le.setEnabled(checked)
        self.paneltresholdA_lbl.setEnabled(checked)
        self.paneltresholdA_spin.setEnabled(checked)

    def colortreshold1_spin_changed_value(self):
        e = (self.colortreshold1_spin.value() > 0)
        self.color1_spin.setEnabled(e)
        self.color1_lbl.setEnabled(e)
        self.colortreshold2_spin.setEnabled(e)
        self.colortreshold2_lbl.setEnabled(e)
        e &= (self.colortreshold2_spin.value() > 0)
        self.color2_spin.setEnabled(e)
        self.color2_lbl.setEnabled(e)

    def colortreshold2_spin_changed_value(self):
        e = (self.colortreshold2_spin.value() > 0)
        self.color2_spin.setEnabled(e)
        self.color2_lbl.setEnabled(e)

    def save_btn_clicked(self):
        logger.debug("save button pressed")
        self.accept()

    def discard_btn_clicked(self):
        logger.debug("discard button pressed")
        self.reject()

    def restoredefaults_btn_clicked(self):
        logger.debug("restore defaults button pressed")
        self.restore_defaults()

    def get_sensor(self):
        if self.sensorP_group.isChecked():
            return self.panelsensor_combo.currentText()
        else:
            return None
        
    def get_config_as_dict(self):
        opt = dict()
        opt["weak"] = self.weak_check.isChecked()
        opt["format"] = self.format_le.text()
        opt["meter_label"] = self.meterlabel_le.text()
        opt["panel_format"] = self.panelformat_le.text()
        opt["timeout"] = self.timeout_spin.value()
        opt["color"] = [self.color0_spin.value(),self.color1_spin.value(),self.color2_spin.value()]
        opt["color_treshold"] = [self.colortreshold1_spin.value(), self.colortreshold2_spin.value()]
        opt["sensor1"] = dict()
        opt["sensor1"]["enabled"] = True
        opt["sensor1"]["name"] = self.sensor1_combo.currentText()
        opt["sensor1"]["max"] = self.maxval_spin.value()
        opt["sensor1"]["decimals"] = self.decimals_spin.value()
        opt["sensor1"]["treshold"] = self.sensor1tresholdA_spin.value()
        opt["sensor2"] = dict()
        opt["sensor2"]["enabled"] = self.sensor2_group.isChecked()
        if opt["sensor2"]["enabled"]:
            opt["sensor2"]["name"] = self.sensor2_combo.currentText()
            opt["sensor2"]["treshold"] = self.sensor2tresholdA_spin.value()
        opt["sensorP"] = dict()
        opt["sensorP"]["enabled"] = self.sensorP_group.isChecked()
        if opt["sensorP"]["enabled"]:
            opt["sensorP"]["name"] = self.panelsensor_combo.currentText()
            opt["sensorP"]["treshold"] = self.paneltresholdA_spin.value()
        opt["wake_sensor"] = self.sensorwake_combo.currentIndex()
        opt["color_sensor"] = self.sensorcolor_combo.currentIndex()
        return opt
    
    def set_config_from_dict(self, opt):
        self.weak_check.setChecked(opt["weak"])
        self.format_le.setText(opt["format"])
        self.meterlabel_le.setText(opt["meter_label"])
        self.panelformat_le.setText(opt["panel_format"])
        self.timeout_spin.setValue(opt["timeout"])
        for value, spinbox in zip(opt["color"], [self.color0_spin, self.color1_spin, self.color2_spin]):
            spinbox.setValue(value)
        s1 = opt["sensor1"]
        self.sensor1_combo.setCurrentText(s1["name"])
        self.maxval_spin.setValue(s1["max"])
        self.decimals_spin.setValue(s1["decimals"])
        self.sensor1tresholdA_spin.setValue(s1["treshold"])
        for value, spinbox in zip(opt["color_treshold"], [self.colortreshold1_spin, self.colortreshold2_spin]):
            spinbox.setValue(value)
        s2 = opt["sensor2"]
        self.sensor2_group.setChecked(s2["enabled"])
        if s2["enabled"]:
            self.sensor2tresholdA_spin.setValue(s2["treshold"])
            self.sensor2_combo.setCurrentText(s2["name"])
        sp = opt["sensorP"]
        self.sensorP_group.setChecked(sp["enabled"])
        if sp["enabled"]:
            self.paneltresholdA_spin.setValue(sp["treshold"])
            self.panelsensor_combo.setCurrentText(sp["name"])
        self.sensorwake_combo.setCurrentIndex(opt["wake_sensor"])
        self.sensorcolor_combo.setCurrentIndex(opt["color_sensor"])