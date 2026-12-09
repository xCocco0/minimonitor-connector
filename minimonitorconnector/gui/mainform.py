"""
@file

@brief Complete Qt designer generated class for the main form

Copyright 2026 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

from PySide6.QtCore import Qt, QEvent
from PySide6.QtGui import QIcon, QAction
from PySide6.QtWidgets import QMainWindow, QLabel, QSystemTrayIcon, QMenu

from PySide6.QtGui import QPainter, QPalette, QPixmap

from minimonitorconnector.gui import __mainform_base as mainform_base
from minimonitorconnector.res import icons
from minimonitorconnector.gui import settings, icon_accent

import logging
logger = logging.getLogger(__name__)

class MainForm(QMainWindow, mainform_base.Ui_MainWindow):

    def __init__(self):
        super().__init__()

    def setupUi(self):
        super().setupUi(self)

        # set icons

        icon = QIcon(icons.ICON_APP)
        self.setWindowIcon(icon)

        self.actions = list()

        icon = icon_accent.IconAccent(icons.ICON_REBOOT)
        self.actionreboot.setIcon(icon)
        self.actions.append(self.actionreboot)

        icon = icon_accent.IconAccent(icons.ICON_START)
        self.actionstart.setIcon(icon)
        self.actions.append(self.actionstart)

        icon = icon_accent.IconAccent(icons.ICON_STOP)
        self.actionstop.setIcon(icon)
        self.actions.append(self.actionstop)

        icon = icon_accent.IconAccent(icons.ICON_SNTP)
        self.actionsntp.setIcon(icon)
        self.actions.append(self.actionsntp)

        icon = icon_accent.IconAccent(icons.ICON_SETWIFI)
        self.actionsetwifi.setIcon(icon)
        self.actions.append(self.actionsetwifi)
        
        icon = icon_accent.IconAccent(icons.ICON_SETTINGS)
        self.actionsettings.setIcon(icon)
        self.actions.append(self.actionsettings)

        icon = icon_accent.IconAccent(icons.ICON_ABOUT)
        self.actionabout.setIcon(icon)
        self.actions.append(self.actionabout)

        icon = icon_accent.IconAccent(icons.ICON_HOSTNAME)
        self.actionhostname.setIcon(icon)
        self.actions.append(self.actionhostname)

        icon = icon_accent.IconAccent(icons.ICON_ENVVAR)
        self.actionenvvar.setIcon(icon)
        self.actions.append(self.actionenvvar)

        icon = icon_accent.IconAccent(icons.ICON_ADD)
        self.actionaddmeter.setIcon(icon)
        self.actions.append(self.actionaddmeter)

        icon = icon_accent.IconAccent(icons.ICON_ADD)
        self.actionaddusbcontrol.setIcon(icon)
        self.actions.append(self.actionaddusbcontrol)

        icon = icon_accent.IconAccent(icons.ICON_FLASH)
        self.actionflash.setIcon(icon)
        self.actions.append(self.actionflash)

        # connect actions

        self.menubar.triggered.connect       (self.actionany_trigger)
        self.actionreboot.triggered.connect  (self.actionreboot_trigger)
        self.actionstart.triggered.connect   (self.actionstart_trigger)
        self.actionstop.triggered.connect    (self.actionstop_trigger)
        self.actionsntp.triggered.connect    (self.actionsntp_trigger)
        self.actionsetwifi.triggered.connect (self.actionsetwifi_trigger)
        self.actionsettings.triggered.connect(self.actionsettings_trigger)
        self.actionabout.triggered.connect   (self.actionabout_trigger)
        self.actionhostname.triggered.connect(self.actionhostname_trigger)
        self.actionenvvar.triggered.connect  (self.actionenvvar_trigger)
        self.actionflash.triggered.connect   (self.actionflash_trigger)
        self.http_radio.clicked.connect      (self.http_radio_clicked)
        self.serial_radio.clicked.connect    (self.serial_radio_clicked)
        self.serial_combo.activated.connect  (self.serial_combo_activated)
        self.start_btn.clicked.connect       (self.start_btn_clicked)
        self.stop_btn.clicked.connect        (self.stop_btn_clicked)

        self.meter_plus_btn.setDefaultAction(self.actionaddmeter)
        self.actionaddmeter.triggered.connect(self.actionaddmeter_trigger)

        self.hid_plus_btn.setDefaultAction(self.actionaddusbcontrol)
        self.actionaddusbcontrol.triggered.connect(self.actionaddusbcontrol_trigger)

        # complete status bar
        
        self.status_state_lbl = QLabel("Status: Stopped", parent=self.statusbar)
        self.statusbar.addPermanentWidget(self.status_state_lbl)

        # system tray icon

        self.sys_tray = QSystemTrayIcon(self)
        icon = QIcon(icons.ICON_APP)
        self.sys_tray.setIcon(icon)
        self.sys_tray.activated.connect(self.sys_tray_activated)

        self.actiontrayshow = QAction(self)
        self.actiontrayshow.setText("Show")
        self.actiontrayshow.triggered.connect(self.actiontrayshow_trigger)
        self.actiontrayexit = QAction(self)
        self.actiontrayexit.setText("Exit")
        self.actiontrayexit.triggered.connect(self.actiontrayexit_trigger)

        self.traymenu = QMenu(self)
        self.traymenu.addAction(self.actiontrayshow)
        self.traymenu.addSeparator()
        self.traymenu.addAction(self.actiontrayexit)

        self.sys_tray.setContextMenu(self.traymenu)
        self.show_from_tray()
    
    ### buttons/actions handlers ###

    # actions

    def actionany_trigger(self, act):
        pass

    def actionreboot_trigger(self):
        pass
    def actionstart_trigger(self):
        pass
    def actionstop_trigger(self):
        pass
    def actionsntp_trigger(self):
        pass
    def actionsetwifi_trigger(self):
        pass
    def actionsettings_trigger(self):
        pass
    def actionabout_trigger(self):
        pass
    def actionhostname_trigger(self):
        pass
    def actionenvvar_trigger(self):
        pass
    def http_radio_clicked(self):
        pass
    def serial_radio_clicked(self):
        pass
    def serial_combo_activated(self):
        pass
    def start_btn_clicked(self):
        pass
    def stop_btn_clicked(self):
        pass
    def actionaddmeter_trigger(self):
        pass
    def actionaddusbcontrol_trigger(self):
        pass
    def actionflash_trigger(self):
        pass

    def sys_tray_activated(self, reason):
        if reason == QSystemTrayIcon.ActivationReason.DoubleClick:
            self.show_from_tray()
    def actiontrayshow_trigger(self):
        self.show_from_tray()
    def actiontrayexit_trigger(self):
        #qApp.quit()
        self.show()
        self.close()

    ### internal functions ###

    def switch_ui_none(self):
        self.serial_frame  .setEnabled(False)
        self.http_frame    .setEnabled(False)
        self.actionreboot  .setEnabled(False)
        self.actionsntp    .setEnabled(False)
        self.actionsetwifi .setEnabled(False)
        self.actionhostname.setEnabled(False)
        self.actionenvvar  .setEnabled(False)
        self.actionflash   .setEnabled(False)

    def switch_ui_http(self):
        self.serial_frame  .setEnabled(False)
        self.http_frame    .setEnabled(True)
        self.actionreboot  .setEnabled(False)
        self.actionsntp    .setEnabled(False)
        self.actionsetwifi .setEnabled(False)
        self.actionhostname.setEnabled(False)
        self.actionenvvar  .setEnabled(False)
        self.actionflash   .setEnabled(False)

    def switch_ui_serial(self):
        self.serial_frame  .setEnabled(True)
        self.http_frame    .setEnabled(False)
        self.actionreboot  .setEnabled(True)
        self.actionsntp    .setEnabled(True)
        self.actionsetwifi .setEnabled(True)
        self.actionhostname.setEnabled(True)
        self.actionenvvar  .setEnabled(True)
        self.actionflash   .setEnabled(True)

    def switch_ui_started(self):
        self.output_te.setEnabled(True)
        self.status_state_lbl.setText("Status: Started")

    def switch_ui_stopped(self):
        self.output_te.setEnabled(False)
        self.status_state_lbl.setText("Status: Stopped")
        self.statusbar.clearMessage()
    
    def hide_to_tray(self):
        logger.debug("Hiding window to tray")
        self.hide()
        self.sys_tray.show()
    
    def show_from_tray(self):
        logger.debug("Showing window from tray")
        self.showNormal()
        self.setWindowState(Qt.WindowActive)
        self.sys_tray.hide()

    #override
    def changeEvent(self, event):
        if event.type() == QEvent.WindowStateChange:
            if self.windowState() & Qt.WindowMinimized:
                self.hide_to_tray()
        super().changeEvent(event)





