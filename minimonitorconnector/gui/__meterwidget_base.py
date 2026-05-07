# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'MeteruHTKAL.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFrame,
    QHBoxLayout, QLabel, QLineEdit, QSizePolicy,
    QSpacerItem, QToolButton, QVBoxLayout, QWidget)

class Ui_Meter(object):
    def setupUi(self, Meter):
        if not Meter.objectName():
            Meter.setObjectName(u"Meter")
        Meter.resize(357, 82)
        self.actionconfig = QAction(Meter)
        self.actionconfig.setObjectName(u"actionconfig")
        self.actionremove = QAction(Meter)
        self.actionremove.setObjectName(u"actionremove")
        self.verticalLayout = QVBoxLayout(Meter)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 4, 0, 4)
        self.main_frame = QFrame(Meter)
        self.main_frame.setObjectName(u"main_frame")
        self.main_frame.setFrameShape(QFrame.Box)
        self.verticalLayout_3 = QVBoxLayout(self.main_frame)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horiz_layout_1 = QHBoxLayout()
        self.horiz_layout_1.setObjectName(u"horiz_layout_1")
        self.meterenabled_check = QCheckBox(self.main_frame)
        self.meterenabled_check.setObjectName(u"meterenabled_check")
        self.meterenabled_check.setChecked(True)

        self.horiz_layout_1.addWidget(self.meterenabled_check)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horiz_layout_1.addItem(self.horizontalSpacer)

        self.delete_btn = QToolButton(self.main_frame)
        self.delete_btn.setObjectName(u"delete_btn")

        self.horiz_layout_1.addWidget(self.delete_btn)

        self.options_btn = QToolButton(self.main_frame)
        self.options_btn.setObjectName(u"options_btn")

        self.horiz_layout_1.addWidget(self.options_btn)


        self.verticalLayout_3.addLayout(self.horiz_layout_1)

        self.horiz_layout_2 = QWidget(self.main_frame)
        self.horiz_layout_2.setObjectName(u"horiz_layout_2")
        sizePolicy = QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.horiz_layout_2.sizePolicy().hasHeightForWidth())
        self.horiz_layout_2.setSizePolicy(sizePolicy)
        self.horizontalLayout_2 = QHBoxLayout(self.horiz_layout_2)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.label_lbl = QLabel(self.horiz_layout_2)
        self.label_lbl.setObjectName(u"label_lbl")

        self.horizontalLayout_2.addWidget(self.label_lbl)

        self.label_le = QLineEdit(self.horiz_layout_2)
        self.label_le.setObjectName(u"label_le")

        self.horizontalLayout_2.addWidget(self.label_le)

        self.sensor_lbl = QLabel(self.horiz_layout_2)
        self.sensor_lbl.setObjectName(u"sensor_lbl")

        self.horizontalLayout_2.addWidget(self.sensor_lbl, 0, Qt.AlignLeft)

        self.sensor_combo = QComboBox(self.horiz_layout_2)
        self.sensor_combo.setObjectName(u"sensor_combo")
        self.sensor_combo.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)

        self.horizontalLayout_2.addWidget(self.sensor_combo)

        self.horizontalLayout_2.setStretch(1, 1)
        self.horizontalLayout_2.setStretch(3, 2)

        self.verticalLayout_3.addWidget(self.horiz_layout_2)


        self.verticalLayout.addWidget(self.main_frame)


        self.retranslateUi(Meter)

        QMetaObject.connectSlotsByName(Meter)
    # setupUi

    def retranslateUi(self, Meter):
        Meter.setWindowTitle(QCoreApplication.translate("Meter", u"Form", None))
        self.actionconfig.setText(QCoreApplication.translate("Meter", u"Meter Config", None))
#if QT_CONFIG(tooltip)
        self.actionconfig.setToolTip(QCoreApplication.translate("Meter", u"Meter configuration", None))
#endif // QT_CONFIG(tooltip)
        self.actionremove.setText(QCoreApplication.translate("Meter", u"Remove Meter", None))
#if QT_CONFIG(tooltip)
        self.actionremove.setToolTip(QCoreApplication.translate("Meter", u"Remove meter", None))
#endif // QT_CONFIG(tooltip)
        self.meterenabled_check.setText(QCoreApplication.translate("Meter", u"Meter 0", None))
        self.delete_btn.setText(QCoreApplication.translate("Meter", u"Delete", None))
        self.options_btn.setText(QCoreApplication.translate("Meter", u"Options", None))
        self.label_lbl.setText(QCoreApplication.translate("Meter", u"Label", None))
        self.sensor_lbl.setText(QCoreApplication.translate("Meter", u"Sensor", None))
    # retranslateUi

