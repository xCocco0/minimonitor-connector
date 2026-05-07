"""
@file flashimageform.py

@brief Complete Qt designer generated class for the flashimage form

Copyright 2026 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QDialog, QDialogButtonBox, QFileDialog, QMessageBox

from minimonitorconnector.gui import __flashimageform_base as flashimageform_base
from minimonitorconnector.res import icons

from os import path

import logging
logger = logging.getLogger(__name__)

class FlashImageForm(QDialog, flashimageform_base.Ui_FlashImageForm):

    def __init__(self, parent):
        super().__init__()
        self.setupUi()
        self.parent = parent # TODO: this needs a rework

    def setupUi(self):
        super().setupUi(self)

        icon = QIcon(icons.ICON_APP)
        self.setWindowIcon(icon)

        self.flash_btn.clicked.connect(self.flash_btn_clicked)
        self.cancel_btn.clicked.connect(self.cancel_btn_clicked)
        self.select_btn.clicked.connect(self.select_choose_clicked)

    ### button actions ###

    def select_choose_clicked(self):
        
        filename = self.select_le.text()
        dir = None
        if filename:
            if path.exists(filename):
                dir = path.dirname(filename)

        filename, _ = QFileDialog.getOpenFileName(self, filter="bin (*.bin)", dir = dir)
        
        if filename:
            self.select_le.setText(filename)
            logger.debug("selected file: %s" % filename)
            self.imageinfo_te.setText(
                "<code><pre>"
                + "Filename: %s\n" % path.basename(filename)
                + self.parent.image_info(filename)
                + "</pre></code>"
            )
            self.imageinfo_te.setEnabled(True)

    def image_info(self):
        pass

    def flash_btn_clicked(self):
        logger.debug("flash button pressed")

        filename = self.select_le.text()

        if not path.exists(filename):
            filename = None

        if filename:
            button = QMessageBox.information(self, "Confirm Image",
                ("Do you want to flash image \"%s\"?\n" % path.basename(filename))
                + "All configs and enviroment variables on Minimonitor will be cleared.",
                buttons=QMessageBox.Yes | QMessageBox.Abort,
                defaultButton=QMessageBox.Abort
                )
            if button == QMessageBox.Yes:
                logger.debug("dialog accepted")
                self.filename = filename
                self.accept()
        else:
            logger.debug("file not found: %s" % filename)
            QMessageBox.warning(self, "Select Image",
                "Please select an image to flash")
        
    def cancel_btn_clicked(self):
        logger.debug("discard button pressed")
        self.filename = None
        self.reject()

    ### other ###






















