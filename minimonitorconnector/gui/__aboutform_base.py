# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'AboutMJGByj.ui'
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
    QHBoxLayout, QLabel, QLayout, QSizePolicy,
    QVBoxLayout, QWidget)

class Ui_About(object):
    def setupUi(self, About):
        if not About.objectName():
            About.setObjectName(u"About")
        About.resize(323, 289)
        self.verticalLayout = QVBoxLayout(About)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setSizeConstraint(QLayout.SetFixedSize)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.icon_lbl = QLabel(About)
        self.icon_lbl.setObjectName(u"icon_lbl")

        self.horizontalLayout.addWidget(self.icon_lbl, 0, Qt.AlignTop)

        self.about_lbl = QLabel(About)
        self.about_lbl.setObjectName(u"about_lbl")
        self.about_lbl.setWordWrap(True)
        self.about_lbl.setMargin(15)
        self.about_lbl.setOpenExternalLinks(True)
        self.about_lbl.setTextInteractionFlags(Qt.TextBrowserInteraction)

        self.horizontalLayout.addWidget(self.about_lbl, 0, Qt.AlignTop)

        self.horizontalLayout.setStretch(1, 1)

        self.verticalLayout.addLayout(self.horizontalLayout)

        self.buttonBox = QDialogButtonBox(About)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setOrientation(Qt.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.Ok)

        self.verticalLayout.addWidget(self.buttonBox)


        self.retranslateUi(About)
        self.buttonBox.accepted.connect(About.accept)
        self.buttonBox.rejected.connect(About.reject)

        QMetaObject.connectSlotsByName(About)
    # setupUi

    def retranslateUi(self, About):
        About.setWindowTitle(QCoreApplication.translate("About", u"Dialog", None))
        self.about_lbl.setText(QCoreApplication.translate("About", u"About <a href=https://github.com>Github<a>", None))
    # retranslateUi

