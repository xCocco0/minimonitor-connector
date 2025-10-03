# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'MiniMonitor ConnectoruRpfES.ui'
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QCheckBox, QComboBox,
    QDialogButtonBox, QFormLayout, QLabel, QLineEdit,
    QSizePolicy, QSpinBox, QTabWidget, QVBoxLayout,
    QWidget)

class Ui_SettingsForm(object):
    def setupUi(self, SettingsForm):
        if not SettingsForm.objectName():
            SettingsForm.setObjectName(u"SettingsForm")
        SettingsForm.resize(316, 347)
        icon = QIcon()
        SettingsForm.setWindowIcon(icon)
        self.verticalLayout_2 = QVBoxLayout(SettingsForm)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.settings_tab = QTabWidget(SettingsForm)
        self.settings_tab.setObjectName(u"settings_tab")
        self.general_tab = QWidget()
        self.general_tab.setObjectName(u"general_tab")
        self.verticalLayout = QVBoxLayout(self.general_tab)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.general_layout = QFormLayout()
        self.general_layout.setObjectName(u"general_layout")
        self.period_lbl = QLabel(self.general_tab)
        self.period_lbl.setObjectName(u"period_lbl")

        self.general_layout.setWidget(0, QFormLayout.LabelRole, self.period_lbl)

        self.period_le = QLineEdit(self.general_tab)
        self.period_le.setObjectName(u"period_le")

        self.general_layout.setWidget(0, QFormLayout.FieldRole, self.period_le)

        self.dramskip_lbl = QLabel(self.general_tab)
        self.dramskip_lbl.setObjectName(u"dramskip_lbl")

        self.general_layout.setWidget(1, QFormLayout.LabelRole, self.dramskip_lbl)

        self.dramskip_spin = QSpinBox(self.general_tab)
        self.dramskip_spin.setObjectName(u"dramskip_spin")

        self.general_layout.setWidget(1, QFormLayout.FieldRole, self.dramskip_spin)


        self.verticalLayout.addLayout(self.general_layout)

        self.settings_tab.addTab(self.general_tab, "")
        self.serial_tab = QWidget()
        self.serial_tab.setObjectName(u"serial_tab")
        self.verticalLayout_3 = QVBoxLayout(self.serial_tab)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.serial_layout = QFormLayout()
        self.serial_layout.setObjectName(u"serial_layout")
        self.baudrate_lbl = QLabel(self.serial_tab)
        self.baudrate_lbl.setObjectName(u"baudrate_lbl")

        self.serial_layout.setWidget(0, QFormLayout.LabelRole, self.baudrate_lbl)

        self.databits_lbl = QLabel(self.serial_tab)
        self.databits_lbl.setObjectName(u"databits_lbl")

        self.serial_layout.setWidget(1, QFormLayout.LabelRole, self.databits_lbl)

        self.stopbits_lbl = QLabel(self.serial_tab)
        self.stopbits_lbl.setObjectName(u"stopbits_lbl")

        self.serial_layout.setWidget(2, QFormLayout.LabelRole, self.stopbits_lbl)

        self.parity_lbl = QLabel(self.serial_tab)
        self.parity_lbl.setObjectName(u"parity_lbl")

        self.serial_layout.setWidget(3, QFormLayout.LabelRole, self.parity_lbl)

        self.rtscts_lbl = QLabel(self.serial_tab)
        self.rtscts_lbl.setObjectName(u"rtscts_lbl")

        self.serial_layout.setWidget(4, QFormLayout.LabelRole, self.rtscts_lbl)

        self.dsrdtr_lbl = QLabel(self.serial_tab)
        self.dsrdtr_lbl.setObjectName(u"dsrdtr_lbl")

        self.serial_layout.setWidget(5, QFormLayout.LabelRole, self.dsrdtr_lbl)

        self.baudrate_combo = QComboBox(self.serial_tab)
        self.baudrate_combo.setObjectName(u"baudrate_combo")
        self.baudrate_combo.setEditable(True)

        self.serial_layout.setWidget(0, QFormLayout.FieldRole, self.baudrate_combo)

        self.databits_combo = QComboBox(self.serial_tab)
        self.databits_combo.setObjectName(u"databits_combo")

        self.serial_layout.setWidget(1, QFormLayout.FieldRole, self.databits_combo)

        self.stopbits_combo = QComboBox(self.serial_tab)
        self.stopbits_combo.setObjectName(u"stopbits_combo")

        self.serial_layout.setWidget(2, QFormLayout.FieldRole, self.stopbits_combo)

        self.parity_combo = QComboBox(self.serial_tab)
        self.parity_combo.setObjectName(u"parity_combo")

        self.serial_layout.setWidget(3, QFormLayout.FieldRole, self.parity_combo)

        self.rtscts_check = QCheckBox(self.serial_tab)
        self.rtscts_check.setObjectName(u"rtscts_check")

        self.serial_layout.setWidget(4, QFormLayout.FieldRole, self.rtscts_check)

        self.dsrdtr_check = QCheckBox(self.serial_tab)
        self.dsrdtr_check.setObjectName(u"dsrdtr_check")

        self.serial_layout.setWidget(5, QFormLayout.FieldRole, self.dsrdtr_check)


        self.verticalLayout_3.addLayout(self.serial_layout)

        self.settings_tab.addTab(self.serial_tab, "")

        self.verticalLayout_2.addWidget(self.settings_tab)

        self.bottom_btnbox = QDialogButtonBox(SettingsForm)
        self.bottom_btnbox.setObjectName(u"bottom_btnbox")
        self.bottom_btnbox.setStandardButtons(QDialogButtonBox.Discard|QDialogButtonBox.RestoreDefaults|QDialogButtonBox.Save)

        self.verticalLayout_2.addWidget(self.bottom_btnbox)

        self.verticalLayout_2.setStretch(0, 1)

        self.retranslateUi(SettingsForm)

        self.settings_tab.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(SettingsForm)
    # setupUi

    def retranslateUi(self, SettingsForm):
        SettingsForm.setWindowTitle(QCoreApplication.translate("SettingsForm", u"Settings", None))
#if QT_CONFIG(tooltip)
        self.period_lbl.setToolTip(QCoreApplication.translate("SettingsForm", u"The period of the task which reads the sensor and sends the data to the MiniMonitor. This value is in milliseconds.", None))
#endif // QT_CONFIG(tooltip)
        self.period_lbl.setText(QCoreApplication.translate("SettingsForm", u"Sampling period", None))
#if QT_CONFIG(tooltip)
        self.dramskip_lbl.setToolTip(QCoreApplication.translate("SettingsForm", u"Since the total DRAM is constant, it is only sent the first time and every N iterations, where N is the value of this setting.", None))
#endif // QT_CONFIG(tooltip)
        self.dramskip_lbl.setText(QCoreApplication.translate("SettingsForm", u"Send total DRAM skip loops", None))
        self.settings_tab.setTabText(self.settings_tab.indexOf(self.general_tab), QCoreApplication.translate("SettingsForm", u"General", None))
        self.baudrate_lbl.setText(QCoreApplication.translate("SettingsForm", u"Baudrate", None))
        self.databits_lbl.setText(QCoreApplication.translate("SettingsForm", u"Data bits", None))
        self.stopbits_lbl.setText(QCoreApplication.translate("SettingsForm", u"Stop bits", None))
        self.parity_lbl.setText(QCoreApplication.translate("SettingsForm", u"Parity", None))
        self.rtscts_lbl.setText(QCoreApplication.translate("SettingsForm", u"RTS/CTS", None))
        self.dsrdtr_lbl.setText(QCoreApplication.translate("SettingsForm", u"DSR/DTR", None))

        self.rtscts_check.setText(QCoreApplication.translate("SettingsForm", u"Enabled", None))
        self.dsrdtr_check.setText(QCoreApplication.translate("SettingsForm", u"Enabled", None))
        self.settings_tab.setTabText(self.settings_tab.indexOf(self.serial_tab), QCoreApplication.translate("SettingsForm", u"Serial", None))
    # retranslateUi

