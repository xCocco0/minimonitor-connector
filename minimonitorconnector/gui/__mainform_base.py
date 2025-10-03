# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'MiniMonitor ConnectoraRjiSP.ui'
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
    QLabel, QLineEdit, QMainWindow, QPushButton,
    QRadioButton, QSizePolicy, QSpacerItem, QStatusBar,
    QTextEdit, QToolBar, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(333, 460)
        icon = QIcon()
        icon.addFile(u"../res/icons8-cpu-96.png", QSize(), QIcon.Normal, QIcon.Off)
        MainWindow.setWindowIcon(icon)
        MainWindow.setIconSize(QSize(24, 24))
        self.actionreboot = QAction(MainWindow)
        self.actionreboot.setObjectName(u"actionreboot")
        icon1 = QIcon()
        icon1.addFile(u"../res/icons_flat/reboot512.png", QSize(), QIcon.Normal, QIcon.Off)
        self.actionreboot.setIcon(icon1)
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

        self.output_te = QTextEdit(self.centralwidget)
        self.output_te.setObjectName(u"output_te")
        self.output_te.setMinimumSize(QSize(0, 162))
        self.output_te.setFrameShape(QFrame.Panel)
        self.output_te.setReadOnly(True)

        self.verticalLayout.addWidget(self.output_te)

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
        self.toolBar = QToolBar(MainWindow)
        self.toolBar.setObjectName(u"toolBar")
        self.toolBar.setMovable(False)
        MainWindow.addToolBar(Qt.TopToolBarArea, self.toolBar)

        self.toolBar.addAction(self.actionreboot)
        self.toolBar.addSeparator()
        self.toolBar.addAction(self.actionstart)
        self.toolBar.addAction(self.actionstop)
        self.toolBar.addSeparator()
        self.toolBar.addAction(self.actionhostname)
        self.toolBar.addAction(self.actionsntp)
        self.toolBar.addAction(self.actionsetwifi)
        self.toolBar.addSeparator()
        self.toolBar.addAction(self.actionsettings)
        self.toolBar.addAction(self.actionabout)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MiniMonitor Connector", None))
        self.actionreboot.setText(QCoreApplication.translate("MainWindow", u"Reboot", None))
#if QT_CONFIG(tooltip)
        self.actionreboot.setToolTip(QCoreApplication.translate("MainWindow", u"Reboot device", None))
#endif // QT_CONFIG(tooltip)
        self.actionsntp.setText(QCoreApplication.translate("MainWindow", u"SNTP", None))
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
        self.serial_radio.setText(QCoreApplication.translate("MainWindow", u"Connect with serial", None))
        self.serial_lbl.setText(QCoreApplication.translate("MainWindow", u"Serial device", None))
        self.http_radio.setText(QCoreApplication.translate("MainWindow", u"Connect with HTTP", None))
        self.http_lbl.setText(QCoreApplication.translate("MainWindow", u"Address", None))
        self.http_le.setText(QCoreApplication.translate("MainWindow", u"http://minimonitor.local", None))
        self.start_btn.setText(QCoreApplication.translate("MainWindow", u"Start", None))
        self.stop_btn.setText(QCoreApplication.translate("MainWindow", u"Stop", None))
        self.toolBar.setWindowTitle(QCoreApplication.translate("MainWindow", u"toolBar", None))
    # retranslateUi

