"""
@file wifiform.py

@brief Complete Qt designer generated class for the WiFi form

Copyright 2025 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QDialog

from minimonitorconnector.gui import __wifiform_base as wifiform_base
from minimonitorconnector.res import icons

import logging
logger = logging.getLogger(__name__)

class WifiForm(QDialog, wifiform_base.Ui_wifi_dialog):

    def __init__(self):
        super().__init__()
        self.setupUi()

    def setupUi(self):
        super().setupUi(self)

        icon = QIcon(icons.ICON_APP)
        self.setWindowIcon(icon)
