# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'MiniMonitor ConnectorahOUsR.ui'
##
## Created by: Qt User Interface Compiler version 6.4.3
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractButton, QApplication, QDialog, QDialogButtonBox,
    QFormLayout, QLabel, QLayout, QLineEdit,
    QSizePolicy, QVBoxLayout, QWidget)

class Ui_wifi_dialog(object):
    def setupUi(self, wifi_dialog):
        if not wifi_dialog.objectName():
            wifi_dialog.setObjectName(u"wifi_dialog")
        icon = QIcon()
        icon.addFile(u"../exit.png", QSize(), QIcon.Normal, QIcon.Off)
        wifi_dialog.setWindowIcon(icon)
        self.verticalLayout = QVBoxLayout(wifi_dialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setSizeConstraint(QLayout.SetFixedSize)
        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.ssid_lbl = QLabel(wifi_dialog)
        self.ssid_lbl.setObjectName(u"ssid_lbl")

        self.formLayout.setWidget(0, QFormLayout.LabelRole, self.ssid_lbl)

        self.password_lbl = QLabel(wifi_dialog)
        self.password_lbl.setObjectName(u"password_lbl")

        self.formLayout.setWidget(1, QFormLayout.LabelRole, self.password_lbl)

        self.ssid_le = QLineEdit(wifi_dialog)
        self.ssid_le.setObjectName(u"ssid_le")
        self.ssid_le.setMinimumSize(QSize(160, 0))

        self.formLayout.setWidget(0, QFormLayout.FieldRole, self.ssid_le)

        self.password_le = QLineEdit(wifi_dialog)
        self.password_le.setObjectName(u"password_le")
        self.password_le.setMinimumSize(QSize(160, 0))
        self.password_le.setEchoMode(QLineEdit.Password)

        self.formLayout.setWidget(1, QFormLayout.FieldRole, self.password_le)


        self.verticalLayout.addLayout(self.formLayout)

        self.wifi_btnbox = QDialogButtonBox(wifi_dialog)
        self.wifi_btnbox.setObjectName(u"wifi_btnbox")
        self.wifi_btnbox.setOrientation(Qt.Horizontal)
        self.wifi_btnbox.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Ok)

        self.verticalLayout.addWidget(self.wifi_btnbox, 0, Qt.AlignBottom)


        self.retranslateUi(wifi_dialog)
        self.wifi_btnbox.accepted.connect(wifi_dialog.accept)
        self.wifi_btnbox.rejected.connect(wifi_dialog.reject)

        QMetaObject.connectSlotsByName(wifi_dialog)
    # setupUi

    def retranslateUi(self, wifi_dialog):
        wifi_dialog.setWindowTitle(QCoreApplication.translate("wifi_dialog", u"WiFi configuration", None))
        self.ssid_lbl.setText(QCoreApplication.translate("wifi_dialog", u"SSID", None))
        self.password_lbl.setText(QCoreApplication.translate("wifi_dialog", u"Password", None))
    # retranslateUi

