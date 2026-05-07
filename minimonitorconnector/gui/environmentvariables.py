"""
@file settingsform.py

@brief Complete Qt designer generated class for the settings form

Copyright 2026 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

from PySide6.QtCore import QCoreApplication, Qt
from PySide6.QtGui import QBrush, QColor, QIcon, QPalette
from PySide6.QtWidgets import QCheckBox, QDialog, QDialogButtonBox, QFormLayout, QHBoxLayout, QLabel, QLineEdit, QMessageBox

from minimonitorconnector.gui import __environmentvariablesform_base as environmentvariables_base
from minimonitorconnector.gui import settings
from minimonitorconnector.res import icons

from re import match

import logging
logger = logging.getLogger(__name__)

class EnvironmentVariablesForm(QDialog, environmentvariables_base.Ui_EnvironmentVariables):

    def __init__(self, config):
        super().__init__()
        self.setupUi(config)

    def setupUi(self, config):
        super().setupUi(self)

        icon = QIcon(icons.ICON_APP)
        self.setWindowIcon(icon)

        self.send_btn.clicked.connect(self.send_btn_clicked)

        self.cancel_btn.clicked.connect(self.cancel_btn_clicked)

        self.entries = dict()

        for name, value in config.items():
            self.add_entry(name, value)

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
    
    def change_color(self, object, color):
        try:
            c = int(color, base=0)
            object.setPalette(self.__palette_from_hex(c))
        except Exception as e:
            logger.error("Error updating color: %s" % str(e))

    def add_entry(self, name, value):
        entry_layout = QHBoxLayout()
        variable_lbl = QLabel(self)
        variable_lbl.setText("<code>%s</code>" % name)
        entry_layout.addWidget(variable_lbl)
        variable_le = QLineEdit(self)
        if match("^COLOR.*", name):
            variable_le.textChanged.connect(lambda v: self.change_color(variable_le, v))
            variable_le.setText("%#08x" % int(value))
        else:
            variable_le.setText(value)
        entry_layout.addWidget(variable_le)
        # self.listentry_layout.setWidget(len(self.entries), QFormLayout.FieldRole, variable_le)
        # self.listentry_layout.setWidget(len(self.entries), QFormLayout.LabelRole, variable_lbl)
        self.listentry_layout.addRow(variable_lbl, variable_le)
        self.entries[name] = dict()
        self.entries[name]["lbl"] = variable_lbl
        self.entries[name]["le"] = variable_le
    
    def get_config(self):
        config = dict()
        for confname, confdict in self.entries.items():
            if "le" in confdict:
                config[confname] = confdict["le"].text()
        return config

    def send_btn_clicked(self):
        logger.debug("save button pressed")
        self.accept()

    def cancel_btn_clicked(self):
        logger.debug("discard button pressed")
        self.reject()


