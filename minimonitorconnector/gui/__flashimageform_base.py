# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'SelectImageeFwEqg.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QFrame, QGroupBox,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QSpacerItem, QTextEdit, QVBoxLayout,
    QWidget)

class Ui_FlashImageForm(object):
    def setupUi(self, FlashImageForm):
        if not FlashImageForm.objectName():
            FlashImageForm.setObjectName(u"FlashImageForm")
        FlashImageForm.resize(452, 318)
        sizePolicy = QSizePolicy(QSizePolicy.Preferred, QSizePolicy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(FlashImageForm.sizePolicy().hasHeightForWidth())
        FlashImageForm.setSizePolicy(sizePolicy)
        FlashImageForm.setSizeGripEnabled(True)
        FlashImageForm.setModal(False)
        self.verticalLayout_3 = QVBoxLayout(FlashImageForm)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.select_group = QGroupBox(FlashImageForm)
        self.select_group.setObjectName(u"select_group")
        self.horizontalLayout = QHBoxLayout(self.select_group)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.select_lbl = QLabel(self.select_group)
        self.select_lbl.setObjectName(u"select_lbl")

        self.horizontalLayout.addWidget(self.select_lbl)

        self.select_le = QLineEdit(self.select_group)
        self.select_le.setObjectName(u"select_le")

        self.horizontalLayout.addWidget(self.select_le)

        self.select_btn = QPushButton(self.select_group)
        self.select_btn.setObjectName(u"select_btn")

        self.horizontalLayout.addWidget(self.select_btn)


        self.verticalLayout_3.addWidget(self.select_group)

        self.imageinfo_te = QTextEdit(FlashImageForm)
        self.imageinfo_te.setObjectName(u"imageinfo_te")
        self.imageinfo_te.setEnabled(False)
        self.imageinfo_te.setMinimumSize(QSize(0, 180))
        self.imageinfo_te.setFrameShape(QFrame.Box)
        self.imageinfo_te.setFrameShadow(QFrame.Plain)
        self.imageinfo_te.setTextInteractionFlags(Qt.TextSelectableByKeyboard|Qt.TextSelectableByMouse)

        self.verticalLayout_3.addWidget(self.imageinfo_te)

        self.buttons_layout = QHBoxLayout()
        self.buttons_layout.setObjectName(u"buttons_layout")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.buttons_layout.addItem(self.horizontalSpacer)

        self.flash_btn = QPushButton(FlashImageForm)
        self.flash_btn.setObjectName(u"flash_btn")

        self.buttons_layout.addWidget(self.flash_btn)

        self.cancel_btn = QPushButton(FlashImageForm)
        self.cancel_btn.setObjectName(u"cancel_btn")

        self.buttons_layout.addWidget(self.cancel_btn)


        self.verticalLayout_3.addLayout(self.buttons_layout)

        self.verticalLayout_3.setStretch(1, 1)

        self.retranslateUi(FlashImageForm)

        QMetaObject.connectSlotsByName(FlashImageForm)
    # setupUi

    def retranslateUi(self, FlashImageForm):
        FlashImageForm.setWindowTitle(QCoreApplication.translate("FlashImageForm", u"Flash Image", None))
        self.select_group.setTitle(QCoreApplication.translate("FlashImageForm", u"Select Image", None))
        self.select_lbl.setText(QCoreApplication.translate("FlashImageForm", u"Image file", None))
        self.select_btn.setText(QCoreApplication.translate("FlashImageForm", u"Choose...", None))
        self.imageinfo_te.setHtml(QCoreApplication.translate("FlashImageForm", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p></body></html>", None))
        self.flash_btn.setText(QCoreApplication.translate("FlashImageForm", u"Flash", None))
        self.cancel_btn.setText(QCoreApplication.translate("FlashImageForm", u"Cancel", None))
    # retranslateUi

