# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ProgressBarFormjDPUjn.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QHBoxLayout, QLabel,
    QProgressBar, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_ProgressBarForm(object):
    def setupUi(self, ProgressBarForm):
        if not ProgressBarForm.objectName():
            ProgressBarForm.setObjectName(u"ProgressBarForm")
        ProgressBarForm.resize(356, 111)
        self.verticalLayout = QVBoxLayout(ProgressBarForm)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.subtitle_lbl = QLabel(ProgressBarForm)
        self.subtitle_lbl.setObjectName(u"subtitle_lbl")

        self.verticalLayout.addWidget(self.subtitle_lbl)

        self.bar = QProgressBar(ProgressBarForm)
        self.bar.setObjectName(u"bar")
        self.bar.setValue(0)
        self.bar.setInvertedAppearance(False)

        self.verticalLayout.addWidget(self.bar)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.continue_btn = QPushButton(ProgressBarForm)
        self.continue_btn.setObjectName(u"continue_btn")
        self.continue_btn.setEnabled(False)

        self.horizontalLayout.addWidget(self.continue_btn)


        self.verticalLayout.addLayout(self.horizontalLayout)


        self.retranslateUi(ProgressBarForm)

        QMetaObject.connectSlotsByName(ProgressBarForm)
    # setupUi

    def retranslateUi(self, ProgressBarForm):
        ProgressBarForm.setWindowTitle(QCoreApplication.translate("ProgressBarForm", u"Progress title", None))
        self.subtitle_lbl.setText(QCoreApplication.translate("ProgressBarForm", u"Progress text", None))
        self.continue_btn.setText(QCoreApplication.translate("ProgressBarForm", u"Continue", None))
    # retranslateUi

