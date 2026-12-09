# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'HIDWidgetOCQrbe.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QLayout, QLineEdit, QSizePolicy, QSpacerItem,
    QToolButton, QVBoxLayout, QWidget)

class Ui_HIDControl(object):
    def setupUi(self, HIDControl):
        if not HIDControl.objectName():
            HIDControl.setObjectName(u"HIDControl")
        HIDControl.resize(357, 58)
        sizePolicy = QSizePolicy(QSizePolicy.Minimum, QSizePolicy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(HIDControl.sizePolicy().hasHeightForWidth())
        HIDControl.setSizePolicy(sizePolicy)
        self.actionconfig = QAction(HIDControl)
        self.actionconfig.setObjectName(u"actionconfig")
        self.actionremove = QAction(HIDControl)
        self.actionremove.setObjectName(u"actionremove")
        self.verticalLayout = QVBoxLayout(HIDControl)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 4, 0, 4)
        self.main_frame = QFrame(HIDControl)
        self.main_frame.setObjectName(u"main_frame")
        sizePolicy1 = QSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.main_frame.sizePolicy().hasHeightForWidth())
        self.main_frame.setSizePolicy(sizePolicy1)
        self.main_frame.setFrameShape(QFrame.Box)
        self.horizontalLayout = QHBoxLayout(self.main_frame)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setSizeConstraint(QLayout.SetMinimumSize)
        self.macro_lbl = QLabel(self.main_frame)
        self.macro_lbl.setObjectName(u"macro_lbl")

        self.horizontalLayout.addWidget(self.macro_lbl)

        self.macro_le = QLineEdit(self.main_frame)
        self.macro_le.setObjectName(u"macro_le")
        self.macro_le.setReadOnly(True)

        self.horizontalLayout.addWidget(self.macro_le)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.delete_btn = QToolButton(self.main_frame)
        self.delete_btn.setObjectName(u"delete_btn")

        self.horizontalLayout.addWidget(self.delete_btn)

        self.options_btn = QToolButton(self.main_frame)
        self.options_btn.setObjectName(u"options_btn")

        self.horizontalLayout.addWidget(self.options_btn)


        self.verticalLayout.addWidget(self.main_frame)


        self.retranslateUi(HIDControl)

        QMetaObject.connectSlotsByName(HIDControl)
    # setupUi

    def retranslateUi(self, HIDControl):
        HIDControl.setWindowTitle(QCoreApplication.translate("HIDControl", u"Form", None))
        self.actionconfig.setText(QCoreApplication.translate("HIDControl", u"Meter Config", None))
#if QT_CONFIG(tooltip)
        self.actionconfig.setToolTip(QCoreApplication.translate("HIDControl", u"Meter configuration", None))
#endif // QT_CONFIG(tooltip)
        self.actionremove.setText(QCoreApplication.translate("HIDControl", u"Remove Meter", None))
#if QT_CONFIG(tooltip)
        self.actionremove.setToolTip(QCoreApplication.translate("HIDControl", u"Remove meter", None))
#endif // QT_CONFIG(tooltip)
        self.macro_lbl.setText(QCoreApplication.translate("HIDControl", u"Macro", None))
        self.delete_btn.setText(QCoreApplication.translate("HIDControl", u"Delete", None))
        self.options_btn.setText(QCoreApplication.translate("HIDControl", u"Options", None))
    # retranslateUi

