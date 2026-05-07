# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'EnvironmentVariableseXCdQb.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QFormLayout, QHBoxLayout,
    QLabel, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_EnvironmentVariables(object):
    def setupUi(self, EnvironmentVariables):
        if not EnvironmentVariables.objectName():
            EnvironmentVariables.setObjectName(u"EnvironmentVariables")
        EnvironmentVariables.resize(364, 155)
        self.verticalLayout = QVBoxLayout(EnvironmentVariables)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.listentry_layout = QFormLayout()
        self.listentry_layout.setObjectName(u"listentry_layout")
        self.header1_lbl = QLabel(EnvironmentVariables)
        self.header1_lbl.setObjectName(u"header1_lbl")
        self.header1_lbl.setMargin(3)

        self.listentry_layout.setWidget(0, QFormLayout.LabelRole, self.header1_lbl)

        self.header2_lbl = QLabel(EnvironmentVariables)
        self.header2_lbl.setObjectName(u"header2_lbl")

        self.listentry_layout.setWidget(0, QFormLayout.FieldRole, self.header2_lbl)


        self.verticalLayout.addLayout(self.listentry_layout)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)

        self.bottom_layout = QHBoxLayout()
        self.bottom_layout.setObjectName(u"bottom_layout")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.bottom_layout.addItem(self.horizontalSpacer)

        self.send_btn = QPushButton(EnvironmentVariables)
        self.send_btn.setObjectName(u"send_btn")

        self.bottom_layout.addWidget(self.send_btn)

        self.cancel_btn = QPushButton(EnvironmentVariables)
        self.cancel_btn.setObjectName(u"cancel_btn")

        self.bottom_layout.addWidget(self.cancel_btn)


        self.verticalLayout.addLayout(self.bottom_layout)

        self.verticalLayout.setStretch(1, 1)

        self.retranslateUi(EnvironmentVariables)

        QMetaObject.connectSlotsByName(EnvironmentVariables)
    # setupUi

    def retranslateUi(self, EnvironmentVariables):
        EnvironmentVariables.setWindowTitle(QCoreApplication.translate("EnvironmentVariables", u"Configure environment variables", None))
        self.header1_lbl.setText(QCoreApplication.translate("EnvironmentVariables", u"Variable name", None))
        self.header2_lbl.setText(QCoreApplication.translate("EnvironmentVariables", u"Value", None))
        self.send_btn.setText(QCoreApplication.translate("EnvironmentVariables", u"Send", None))
        self.cancel_btn.setText(QCoreApplication.translate("EnvironmentVariables", u"Cancel", None))
    # retranslateUi

