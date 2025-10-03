"""
@file aboutform.py

@brief Complete Qt designer generated class for the about form

Copyright 2025 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

from PySide6.QtGui import QIcon, QPixmap
from PySide6.QtWidgets import QDialog

import minimonitorconnector
from minimonitorconnector.gui import __aboutform_base as aboutform_base
from minimonitorconnector.res import icons

import logging
logger = logging.getLogger(__name__)

class AboutForm(QDialog, aboutform_base.Ui_About):

    def __init__(self):
        super().__init__()
        self.setupUi()

    def setupUi(self):
        super().setupUi(self)

        icon = QIcon(icons.ICON_APP)
        self.setWindowIcon(icon)
        
        pixmap = QPixmap(icons.ICON_APP)
        self.icon_lbl.setPixmap(pixmap)

        self.about_lbl.setText(""
        +r"<b>MiniMonitor Connector</b><br>"
        +r"Version %s<br>" % minimonitorconnector.__version__
        +r"<br>"
        +"Source code: <a href=\"https://github.com/xCocco0/minimonitor-connector\">Github</a><br>"
        +"<br>"
        +"Report a bug: <a href=\"https://github.com/xCocco0/minimonitor-connector/issues/new/choose\">Github Issues</a><br>"
        +"<br>"
        +"Icons:<br>"
        +"Vectors and icons by <a href=\"https://www.figma.com/community/file/1166831539721848736?ref=svgrepo.com\" target=\"_blank\">Solar Icons</a> in CC Attribution License via <a href=\"https://www.svgrepo.com/\" target=\"_blank\">SVG Repo</a>"
        )











