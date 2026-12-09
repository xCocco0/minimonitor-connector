"""
@file

@brief Complete Qt designer generated class for the HID-control options form

Copyright 2026 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

from PySide6.QtGui import QBrush, QColor, QIcon, QPalette
from PySide6.QtWidgets import QDialog, QFileDialog, QTableWidgetItem

from minimonitorconnector.gui import __hidoptform_base as hidoptform_base
from minimonitorconnector.res import icons
import json

import logging
logger = logging.getLogger(__name__)

class HIDOptForm(QDialog, hidoptform_base.Ui_HIDOptionsForm):

    SINGLE_BUTTON = 0
    MATRIX_BUTTON = 1
    TOUCHPAD_BUTTON = 2

    SINGLE_CLICK = 0
    TOGGLE_CLICK = 1
    CONTINUOUS_CLICK = 2

    def __init__(self):
        super().__init__()
        self.setupUi()

    def setupUi(self):
        super().setupUi(self)

        icon = QIcon(icons.ICON_APP)
        self.setWindowIcon(icon)

        self.save_btn.clicked.connect(self.save_btn_clicked)
        self.defaults_btn.clicked.connect(self.restoredefaults_btn_clicked)
        self.export_btn.clicked.connect(self.export_btn_clicked)
        self.import_btn.clicked.connect(self.import_btn_clicked)

        #self.sensorP_group.toggled.connect(self.panel_check_toggled)
        self.controltype_combo.currentIndexChanged.connect(self.controltype_changed)
        self.controltype_combo.currentIndexChanged.emit(0)

        self.bsingle_behaviour_combo.currentIndexChanged.connect(self.clickbehaviour_changed)
        self.bsingle_behaviour_combo.setCurrentIndex(0)

        self.bsingle_periodic_group.toggled.connect(self.periodic_toggled)

        self.restore_defaults()

    def controltype_changed(self, value):
        if value == self.SINGLE_BUTTON:
            self.bsingle_group.setHidden(False)
            self.bmatrix_group.setHidden(True)
            self.touchpad_group.setHidden(True)
        elif value == self.MATRIX_BUTTON:
            self.bsingle_group.setHidden(True)
            self.bmatrix_group.setHidden(False)
            self.touchpad_group.setHidden(True)
        elif value == self.TOUCHPAD_BUTTON:
            self.bsingle_group.setHidden(True)
            self.bmatrix_group.setHidden(True)
            self.touchpad_group.setHidden(False)

    def clickbehaviour_changed(self, value):
        if value == self.SINGLE_CLICK:
            self.bsingle_periodic_group.setEnabled(False)
            self.bsingle_periodic_group.setChecked(False)
        else:
            self.bsingle_periodic_group.setEnabled(True)

    def periodic_toggled(self, checked):
        if checked == False:
            self.bsingle_period_spin.setValue(0)
            self.bsingle_jitter_spin.setValue(0)

    def export_btn_clicked(self):
        filename, _ = QFileDialog.getSaveFileName(self, filter="JSON (*.json)")
        if filename:
            logger.info("Saving config to %s" % filename)
            with open(filename, "w") as f:
                json.dump(self.get_config_as_dict(), f, indent=4)

    def import_btn_clicked(self):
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

        self.bsingle_macro_le.setText("")
        self.bsingle_iconname_le.setText("")
        self.bsingle_behaviour_combo.setCurrentIndex(self.SINGLE_BUTTON)
        self.bsingle_periodic_group.setChecked(False)
        self.bsingle_jitter_spin.setValue(0)
        self.bsingle_period_spin.setValue(0)

        for j in range(self.bmatrix_table.columnCount()):
            for i in range(self.bmatrix_table.rowCount()):
                self.bmatrix_table.setItem(i,j, QTableWidgetItem(""))

        self.touchpad_xsens_spin.setValue(20)
        self.touchpad_ysens_spin.setValue(20)

    def save_btn_clicked(self):
        logger.debug("save button pressed")
        self.accept()

    def discard_btn_clicked(self):
        logger.debug("discard button pressed")
        self.reject()

    def restoredefaults_btn_clicked(self):
        logger.debug("restore defaults button pressed")
        self.restore_defaults()
        
    def get_config_as_dict(self):
        opt = dict()

        opt["type"] = self.controltype_combo.currentIndex()

        opt["bsingle"] = dict()
        if opt["type"] == self.SINGLE_BUTTON:
            opt["bsingle"]["macro"] = self.bsingle_macro_le.text()
            opt["bsingle"]["icon_name"] = self.bsingle_iconname_le.text()
            opt["bsingle"]["behaviour"] = self.bsingle_behaviour_combo.currentIndex()
            opt["bsingle"]["jitter"] = self.bsingle_jitter_spin.value()
            opt["bsingle"]["period"] = self.bsingle_period_spin.value()

        opt["bmatrix"] = dict()
        if opt["type"] == self.MATRIX_BUTTON:
            opt["bmatrix"]["macros"] = [
                    self.bmatrix_table.item(i, 0).text()
                    for i in range(self.bmatrix_table.rowCount())]
            opt["bmatrix"]["icons"] = [
                    self.bmatrix_table.item(i, 1).text()
                    for i in range(self.bmatrix_table.rowCount())]

        opt["btouchpad"] = dict()
        if opt["type"] == self.TOUCHPAD_BUTTON:
            opt["btouchpad"]["x_sens"] = self.touchpad_xsens_spin.value()
            opt["btouchpad"]["y_sens"] = self.touchpad_ysens_spin.value()

        return opt
    
    def set_config_from_dict(self, opt):

        control_type = opt.get("type", 0)
        self.controltype_combo.setCurrentIndex(control_type)

        # Single button config
        if control_type == self.SINGLE_BUTTON:
            bsingle = opt.get("bsingle", {})
            self.bsingle_macro_le.setText(bsingle.get("macro", ""))
            self.bsingle_iconname_le.setText(bsingle.get("icon_name", ""))
            self.bsingle_behaviour_combo.setCurrentIndex(bsingle.get("behaviour", ""))
            self.bsingle_periodic_group.setChecked(bsingle.get("period", 0) > 0)
            self.bsingle_period_spin.setValue(bsingle.get("period", 0))
            self.bsingle_jitter_spin.setValue(bsingle.get("jitter", 0))

        if control_type == self.MATRIX_BUTTON:
            bmatrix = opt.get("bmatrix", {})
            rows = self.bmatrix_table.rowCount()
            for i, macro in enumerate(bmatrix.get("macros", [])):
                if i < rows:
                    self.bmatrix_table.setItem(i, 0, QTableWidgetItem(macro))
            for i, icon in enumerate(bmatrix.get("icons", [])):
                if i < rows:
                    self.bmatrix_table.setItem(i, 1, QTableWidgetItem(icon))

        if control_type == self.TOUCHPAD_BUTTON:
            btouchpad = opt.get("btouchpad")
            self.touchpad_xsens_spin.setValue(btouchpad.get("x_sens"))
            self.touchpad_ysens_spin.setValue(btouchpad.get("y_sens"))