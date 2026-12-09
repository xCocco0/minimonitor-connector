# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'MiniMonitor ConnectormyyQbW.ui'
##
## Created by: Qt User Interface Compiler version 6.4.3
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QHBoxLayout,
    QLabel, QLineEdit, QMainWindow, QMenu,
    QMenuBar, QPushButton, QRadioButton, QScrollArea,
    QSizePolicy, QSpacerItem, QStatusBar, QTabWidget,
    QTextEdit, QToolButton, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(385, 549)
        icon = QIcon()
        icon.addFile(u"D:/Cocco/esp/minimonitor/minimonitor-connector/minimonitorconnector/res/icons8-cpu-96.png", QSize(), QIcon.Normal, QIcon.Off)
        MainWindow.setWindowIcon(icon)
        MainWindow.setIconSize(QSize(24, 24))
        self.actionreboot = QAction(MainWindow)
        self.actionreboot.setObjectName(u"actionreboot")
        self.actionsntp = QAction(MainWindow)
        self.actionsntp.setObjectName(u"actionsntp")
        self.actionsetwifi = QAction(MainWindow)
        self.actionsetwifi.setObjectName(u"actionsetwifi")
        self.actionstart = QAction(MainWindow)
        self.actionstart.setObjectName(u"actionstart")
        self.actionstop = QAction(MainWindow)
        self.actionstop.setObjectName(u"actionstop")
        self.actionsettings = QAction(MainWindow)
        self.actionsettings.setObjectName(u"actionsettings")
        self.actionabout = QAction(MainWindow)
        self.actionabout.setObjectName(u"actionabout")
        self.actionhostname = QAction(MainWindow)
        self.actionhostname.setObjectName(u"actionhostname")
        self.actionenvvar = QAction(MainWindow)
        self.actionenvvar.setObjectName(u"actionenvvar")
        self.actionaddmeter = QAction(MainWindow)
        self.actionaddmeter.setObjectName(u"actionaddmeter")
        self.actionflash = QAction(MainWindow)
        self.actionflash.setObjectName(u"actionflash")
        self.actionaddusbcontrol = QAction(MainWindow)
        self.actionaddusbcontrol.setObjectName(u"actionaddusbcontrol")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_2 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.serial_radio = QRadioButton(self.centralwidget)
        self.serial_radio.setObjectName(u"serial_radio")

        self.verticalLayout.addWidget(self.serial_radio)

        self.serial_frame = QFrame(self.centralwidget)
        self.serial_frame.setObjectName(u"serial_frame")
        self.serial_frame.setFrameShape(QFrame.Box)
        self.serial_frame.setFrameShadow(QFrame.Plain)
        self.horizontalLayout = QHBoxLayout(self.serial_frame)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.serial_lbl = QLabel(self.serial_frame)
        self.serial_lbl.setObjectName(u"serial_lbl")

        self.horizontalLayout.addWidget(self.serial_lbl)

        self.serial_combo = QComboBox(self.serial_frame)
        self.serial_combo.setObjectName(u"serial_combo")
        self.serial_combo.setEditable(True)

        self.horizontalLayout.addWidget(self.serial_combo)

        self.horizontalLayout.setStretch(0, 1)
        self.horizontalLayout.setStretch(1, 2)

        self.verticalLayout.addWidget(self.serial_frame)

        self.http_radio = QRadioButton(self.centralwidget)
        self.http_radio.setObjectName(u"http_radio")

        self.verticalLayout.addWidget(self.http_radio)

        self.http_frame = QFrame(self.centralwidget)
        self.http_frame.setObjectName(u"http_frame")
        self.http_frame.setFrameShape(QFrame.Box)
        self.http_frame.setFrameShadow(QFrame.Plain)
        self.horizontalLayout_4 = QHBoxLayout(self.http_frame)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.http_lbl = QLabel(self.http_frame)
        self.http_lbl.setObjectName(u"http_lbl")

        self.horizontalLayout_4.addWidget(self.http_lbl)

        self.http_le = QLineEdit(self.http_frame)
        self.http_le.setObjectName(u"http_le")
        self.http_le.setMinimumSize(QSize(160, 0))

        self.horizontalLayout_4.addWidget(self.http_le)

        self.horizontalLayout_4.setStretch(0, 1)
        self.horizontalLayout_4.setStretch(1, 2)

        self.verticalLayout.addWidget(self.http_frame)

        self.middle_spacer = QSpacerItem(40, 10, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.verticalLayout.addItem(self.middle_spacer)

        self.main_tab = QTabWidget(self.centralwidget)
        self.main_tab.setObjectName(u"main_tab")
        self.main_tab_home = QWidget()
        self.main_tab_home.setObjectName(u"main_tab_home")
        self.verticalLayout_3 = QVBoxLayout(self.main_tab_home)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.output_te = QTextEdit(self.main_tab_home)
        self.output_te.setObjectName(u"output_te")
        self.output_te.setFrameShape(QFrame.Box)
        self.output_te.setFrameShadow(QFrame.Plain)
        self.output_te.setReadOnly(True)

        self.verticalLayout_3.addWidget(self.output_te)

        self.main_tab.addTab(self.main_tab_home, "")
        self.main_tab_config = QWidget()
        self.main_tab_config.setObjectName(u"main_tab_config")
        self.verticalLayout_5 = QVBoxLayout(self.main_tab_config)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.meter_scroll = QScrollArea(self.main_tab_config)
        self.meter_scroll.setObjectName(u"meter_scroll")
        self.meter_scroll.setFrameShape(QFrame.Box)
        self.meter_scroll.setFrameShadow(QFrame.Plain)
        self.meter_scroll.setWidgetResizable(True)
        self.meter_scroll_cont = QWidget()
        self.meter_scroll_cont.setObjectName(u"meter_scroll_cont")
        self.meter_scroll_cont.setGeometry(QRect(0, 0, 339, 32))
        sizePolicy = QSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.meter_scroll_cont.sizePolicy().hasHeightForWidth())
        self.meter_scroll_cont.setSizePolicy(sizePolicy)
        self.verticalLayout_4 = QVBoxLayout(self.meter_scroll_cont)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(8, 0, 8, 0)
        self.meter_list_frame = QWidget(self.meter_scroll_cont)
        self.meter_list_frame.setObjectName(u"meter_list_frame")
        self.meter_list_layout = QVBoxLayout(self.meter_list_frame)
        self.meter_list_layout.setSpacing(0)
        self.meter_list_layout.setObjectName(u"meter_list_layout")
        self.meter_list_layout.setContentsMargins(0, 4, 0, 4)

        self.verticalLayout_4.addWidget(self.meter_list_frame)

        self.meter_plus_layout = QHBoxLayout()
        self.meter_plus_layout.setObjectName(u"meter_plus_layout")
        self.meter_plus_layout.setContentsMargins(0, 0, 0, 0)
        self.meter_plus_btn = QToolButton(self.meter_scroll_cont)
        self.meter_plus_btn.setObjectName(u"meter_plus_btn")
        self.meter_plus_btn.setIconSize(QSize(24, 24))

        self.meter_plus_layout.addWidget(self.meter_plus_btn)

        self.meter_spacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.meter_plus_layout.addItem(self.meter_spacer)


        self.verticalLayout_4.addLayout(self.meter_plus_layout)

        self.meter_scroll.setWidget(self.meter_scroll_cont)

        self.verticalLayout_5.addWidget(self.meter_scroll)

        self.main_tab.addTab(self.main_tab_config, "")
        self.main_tab_hid = QWidget()
        self.main_tab_hid.setObjectName(u"main_tab_hid")
        self.verticalLayout_7 = QVBoxLayout(self.main_tab_hid)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.hid_scroll = QScrollArea(self.main_tab_hid)
        self.hid_scroll.setObjectName(u"hid_scroll")
        self.hid_scroll.setFrameShape(QFrame.Box)
        self.hid_scroll.setFrameShadow(QFrame.Plain)
        self.hid_scroll.setWidgetResizable(True)
        self.hid_scroll_cont = QWidget()
        self.hid_scroll_cont.setObjectName(u"hid_scroll_cont")
        self.hid_scroll_cont.setGeometry(QRect(0, 0, 339, 32))
        sizePolicy.setHeightForWidth(self.hid_scroll_cont.sizePolicy().hasHeightForWidth())
        self.hid_scroll_cont.setSizePolicy(sizePolicy)
        self.verticalLayout_6 = QVBoxLayout(self.hid_scroll_cont)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(8, 0, 8, 0)
        self.hid_list_frame = QWidget(self.hid_scroll_cont)
        self.hid_list_frame.setObjectName(u"hid_list_frame")
        self.meter_list_layout_2 = QVBoxLayout(self.hid_list_frame)
        self.meter_list_layout_2.setSpacing(0)
        self.meter_list_layout_2.setObjectName(u"meter_list_layout_2")
        self.meter_list_layout_2.setContentsMargins(0, 4, 0, 4)

        self.verticalLayout_6.addWidget(self.hid_list_frame)

        self.hid_plus_layout = QHBoxLayout()
        self.hid_plus_layout.setObjectName(u"hid_plus_layout")
        self.hid_plus_layout.setContentsMargins(0, 0, 0, 0)
        self.hid_plus_btn = QToolButton(self.hid_scroll_cont)
        self.hid_plus_btn.setObjectName(u"hid_plus_btn")
        self.hid_plus_btn.setIconSize(QSize(24, 24))

        self.hid_plus_layout.addWidget(self.hid_plus_btn)

        self.hid_spacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.hid_plus_layout.addItem(self.hid_spacer)


        self.verticalLayout_6.addLayout(self.hid_plus_layout)

        self.hid_scroll.setWidget(self.hid_scroll_cont)

        self.verticalLayout_7.addWidget(self.hid_scroll)

        self.main_tab.addTab(self.main_tab_hid, "")

        self.verticalLayout.addWidget(self.main_tab)

        self.buttons_layout = QHBoxLayout()
        self.buttons_layout.setObjectName(u"buttons_layout")
        self.buttons_spacer = QSpacerItem(0, 0, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.buttons_layout.addItem(self.buttons_spacer)

        self.start_btn = QPushButton(self.centralwidget)
        self.start_btn.setObjectName(u"start_btn")

        self.buttons_layout.addWidget(self.start_btn)

        self.stop_btn = QPushButton(self.centralwidget)
        self.stop_btn.setObjectName(u"stop_btn")

        self.buttons_layout.addWidget(self.stop_btn)

        self.buttons_layout.setStretch(0, 1)

        self.verticalLayout.addLayout(self.buttons_layout)

        self.verticalLayout.setStretch(5, 1)

        self.verticalLayout_2.addLayout(self.verticalLayout)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 385, 22))
        self.device_menu = QMenu(self.menubar)
        self.device_menu.setObjectName(u"device_menu")
        self.connector_menu = QMenu(self.menubar)
        self.connector_menu.setObjectName(u"connector_menu")
        self.help_menu = QMenu(self.menubar)
        self.help_menu.setObjectName(u"help_menu")
        MainWindow.setMenuBar(self.menubar)

        self.menubar.addAction(self.connector_menu.menuAction())
        self.menubar.addAction(self.device_menu.menuAction())
        self.menubar.addAction(self.help_menu.menuAction())
        self.device_menu.addAction(self.actionreboot)
        self.device_menu.addSeparator()
        self.device_menu.addAction(self.actionsetwifi)
        self.device_menu.addAction(self.actionhostname)
        self.device_menu.addAction(self.actionenvvar)
        self.device_menu.addAction(self.actionsntp)
        self.device_menu.addSeparator()
        self.device_menu.addAction(self.actionflash)
        self.connector_menu.addAction(self.actionstart)
        self.connector_menu.addAction(self.actionstop)
        self.connector_menu.addSeparator()
        self.connector_menu.addAction(self.actionsettings)
        self.help_menu.addAction(self.actionabout)

        self.retranslateUi(MainWindow)

        self.main_tab.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MiniMonitor Connector", None))
        self.actionreboot.setText(QCoreApplication.translate("MainWindow", u"Reboot", None))
#if QT_CONFIG(tooltip)
        self.actionreboot.setToolTip(QCoreApplication.translate("MainWindow", u"Reboot device", None))
#endif // QT_CONFIG(tooltip)
        self.actionsntp.setText(QCoreApplication.translate("MainWindow", u"Trigger SNTP", None))
#if QT_CONFIG(tooltip)
        self.actionsntp.setToolTip(QCoreApplication.translate("MainWindow", u"Trigger SNTP sync", None))
#endif // QT_CONFIG(tooltip)
        self.actionsetwifi.setText(QCoreApplication.translate("MainWindow", u"Set WiFi", None))
#if QT_CONFIG(tooltip)
        self.actionsetwifi.setToolTip(QCoreApplication.translate("MainWindow", u"Set WiFi configuration", None))
#endif // QT_CONFIG(tooltip)
        self.actionstart.setText(QCoreApplication.translate("MainWindow", u"Start", None))
#if QT_CONFIG(tooltip)
        self.actionstart.setToolTip(QCoreApplication.translate("MainWindow", u"Start", None))
#endif // QT_CONFIG(tooltip)
        self.actionstop.setText(QCoreApplication.translate("MainWindow", u"Stop", None))
#if QT_CONFIG(tooltip)
        self.actionstop.setToolTip(QCoreApplication.translate("MainWindow", u"Stop", None))
#endif // QT_CONFIG(tooltip)
        self.actionsettings.setText(QCoreApplication.translate("MainWindow", u"Settings", None))
#if QT_CONFIG(tooltip)
        self.actionsettings.setToolTip(QCoreApplication.translate("MainWindow", u"Settings", None))
#endif // QT_CONFIG(tooltip)
        self.actionabout.setText(QCoreApplication.translate("MainWindow", u"About", None))
#if QT_CONFIG(tooltip)
        self.actionabout.setToolTip(QCoreApplication.translate("MainWindow", u"About", None))
#endif // QT_CONFIG(tooltip)
        self.actionhostname.setText(QCoreApplication.translate("MainWindow", u"Set hostname", None))
#if QT_CONFIG(tooltip)
        self.actionhostname.setToolTip(QCoreApplication.translate("MainWindow", u"Set hostname", None))
#endif // QT_CONFIG(tooltip)
        self.actionenvvar.setText(QCoreApplication.translate("MainWindow", u"Environment variables", None))
        self.actionaddmeter.setText(QCoreApplication.translate("MainWindow", u"Add meter", None))
#if QT_CONFIG(tooltip)
        self.actionaddmeter.setToolTip(QCoreApplication.translate("MainWindow", u"Add a meter", None))
#endif // QT_CONFIG(tooltip)
        self.actionflash.setText(QCoreApplication.translate("MainWindow", u"Flash New Image", None))
#if QT_CONFIG(tooltip)
        self.actionflash.setToolTip(QCoreApplication.translate("MainWindow", u"Flash New Image", None))
#endif // QT_CONFIG(tooltip)
        self.actionaddusbcontrol.setText(QCoreApplication.translate("MainWindow", u"Add USB control", None))
#if QT_CONFIG(tooltip)
        self.actionaddusbcontrol.setToolTip(QCoreApplication.translate("MainWindow", u"Add a USB control widget", None))
#endif // QT_CONFIG(tooltip)
        self.serial_radio.setText(QCoreApplication.translate("MainWindow", u"Connect with serial", None))
        self.serial_lbl.setText(QCoreApplication.translate("MainWindow", u"Serial device", None))
        self.http_radio.setText(QCoreApplication.translate("MainWindow", u"Connect with HTTP", None))
        self.http_lbl.setText(QCoreApplication.translate("MainWindow", u"Address", None))
        self.http_le.setText(QCoreApplication.translate("MainWindow", u"http://minimonitor.local", None))
        self.main_tab.setTabText(self.main_tab.indexOf(self.main_tab_home), QCoreApplication.translate("MainWindow", u"Home", None))
        self.meter_plus_btn.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.main_tab.setTabText(self.main_tab.indexOf(self.main_tab_config), QCoreApplication.translate("MainWindow", u"Sensor configuration", None))
        self.hid_plus_btn.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.main_tab.setTabText(self.main_tab.indexOf(self.main_tab_hid), QCoreApplication.translate("MainWindow", u"USB-HID controls", None))
        self.start_btn.setText(QCoreApplication.translate("MainWindow", u"Start", None))
        self.stop_btn.setText(QCoreApplication.translate("MainWindow", u"Stop", None))
        self.device_menu.setTitle(QCoreApplication.translate("MainWindow", u"Device", None))
        self.connector_menu.setTitle(QCoreApplication.translate("MainWindow", u"Connector", None))
        self.help_menu.setTitle(QCoreApplication.translate("MainWindow", u"Help", None))
    # retranslateUi

