# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'MeterOptionsDialogXWhTzl.ui'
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
from PySide6.QtWidgets import (QAbstractSpinBox, QApplication, QCheckBox, QComboBox,
    QDialog, QFormLayout, QGroupBox, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QSpinBox, QTabWidget, QVBoxLayout,
    QWidget)

class Ui_MeterOptions(object):
    def setupUi(self, MeterOptions):
        if not MeterOptions.objectName():
            MeterOptions.setObjectName(u"MeterOptions")
        MeterOptions.resize(420, 447)
        self.verticalLayout = QVBoxLayout(MeterOptions)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.main_tab = QTabWidget(MeterOptions)
        self.main_tab.setObjectName(u"main_tab")
        self.generaltab_widget = QWidget()
        self.generaltab_widget.setObjectName(u"generaltab_widget")
        self.verticalLayout_11 = QVBoxLayout(self.generaltab_widget)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.main_form = QFormLayout()
        self.main_form.setObjectName(u"main_form")
        self.timeout_lbl = QLabel(self.generaltab_widget)
        self.timeout_lbl.setObjectName(u"timeout_lbl")

        self.main_form.setWidget(0, QFormLayout.LabelRole, self.timeout_lbl)

        self.timeout_layout = QHBoxLayout()
        self.timeout_layout.setObjectName(u"timeout_layout")
        self.timeout_spin = QSpinBox(self.generaltab_widget)
        self.timeout_spin.setObjectName(u"timeout_spin")
        self.timeout_spin.setMinimum(-2147483647)
        self.timeout_spin.setMaximum(2147483647)
        self.timeout_spin.setValue(5000)

        self.timeout_layout.addWidget(self.timeout_spin)

        self.timeout_ms_lbl = QLabel(self.generaltab_widget)
        self.timeout_ms_lbl.setObjectName(u"timeout_ms_lbl")

        self.timeout_layout.addWidget(self.timeout_ms_lbl)

        self.timeout_layout.setStretch(0, 1)

        self.main_form.setLayout(0, QFormLayout.FieldRole, self.timeout_layout)

        self.sensorwake_lbl = QLabel(self.generaltab_widget)
        self.sensorwake_lbl.setObjectName(u"sensorwake_lbl")

        self.main_form.setWidget(1, QFormLayout.LabelRole, self.sensorwake_lbl)

        self.sensorwake_combo = QComboBox(self.generaltab_widget)
        self.sensorwake_combo.setObjectName(u"sensorwake_combo")
        self.sensorwake_combo.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)

        self.main_form.setWidget(1, QFormLayout.FieldRole, self.sensorwake_combo)

        self.format_lbl = QLabel(self.generaltab_widget)
        self.format_lbl.setObjectName(u"format_lbl")

        self.main_form.setWidget(2, QFormLayout.LabelRole, self.format_lbl)

        self.format_le = QLineEdit(self.generaltab_widget)
        self.format_le.setObjectName(u"format_le")
        self.format_le.setMaxLength(64)

        self.main_form.setWidget(2, QFormLayout.FieldRole, self.format_le)


        self.verticalLayout_11.addLayout(self.main_form)

        self.weak_check = QCheckBox(self.generaltab_widget)
        self.weak_check.setObjectName(u"weak_check")

        self.verticalLayout_11.addWidget(self.weak_check)

        self.meterbar_group = QGroupBox(self.generaltab_widget)
        self.meterbar_group.setObjectName(u"meterbar_group")
        self.verticalLayout_12 = QVBoxLayout(self.meterbar_group)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.meterbar_form = QFormLayout()
        self.meterbar_form.setObjectName(u"meterbar_form")
        self.meterlabel_lbl = QLabel(self.meterbar_group)
        self.meterlabel_lbl.setObjectName(u"meterlabel_lbl")

        self.meterbar_form.setWidget(0, QFormLayout.LabelRole, self.meterlabel_lbl)

        self.meterlabel_le = QLineEdit(self.meterbar_group)
        self.meterlabel_le.setObjectName(u"meterlabel_le")
        self.meterlabel_le.setMaxLength(64)

        self.meterbar_form.setWidget(0, QFormLayout.FieldRole, self.meterlabel_le)

        self.color0_lbl = QLabel(self.meterbar_group)
        self.color0_lbl.setObjectName(u"color0_lbl")

        self.meterbar_form.setWidget(1, QFormLayout.LabelRole, self.color0_lbl)

        self.color0_spin = QSpinBox(self.meterbar_group)
        self.color0_spin.setObjectName(u"color0_spin")
        self.color0_spin.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.color0_spin.setMaximum(16777215)
        self.color0_spin.setSingleStep(0)
        self.color0_spin.setValue(11656689)
        self.color0_spin.setDisplayIntegerBase(16)

        self.meterbar_form.setWidget(1, QFormLayout.FieldRole, self.color0_spin)

        self.colortreshold1_lbl = QLabel(self.meterbar_group)
        self.colortreshold1_lbl.setObjectName(u"colortreshold1_lbl")

        self.meterbar_form.setWidget(2, QFormLayout.LabelRole, self.colortreshold1_lbl)

        self.colortreshold1_spin = QSpinBox(self.meterbar_group)
        self.colortreshold1_spin.setObjectName(u"colortreshold1_spin")
        self.colortreshold1_spin.setMinimum(0)
        self.colortreshold1_spin.setMaximum(2147483647)
        self.colortreshold1_spin.setValue(0)

        self.meterbar_form.setWidget(2, QFormLayout.FieldRole, self.colortreshold1_spin)

        self.color1_lbl = QLabel(self.meterbar_group)
        self.color1_lbl.setObjectName(u"color1_lbl")

        self.meterbar_form.setWidget(3, QFormLayout.LabelRole, self.color1_lbl)

        self.color1_spin = QSpinBox(self.meterbar_group)
        self.color1_spin.setObjectName(u"color1_spin")
        self.color1_spin.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.color1_spin.setMaximum(16777215)
        self.color1_spin.setSingleStep(0)
        self.color1_spin.setValue(15065468)
        self.color1_spin.setDisplayIntegerBase(16)

        self.meterbar_form.setWidget(3, QFormLayout.FieldRole, self.color1_spin)

        self.colortreshold2_lbl = QLabel(self.meterbar_group)
        self.colortreshold2_lbl.setObjectName(u"colortreshold2_lbl")

        self.meterbar_form.setWidget(4, QFormLayout.LabelRole, self.colortreshold2_lbl)

        self.colortreshold2_spin = QSpinBox(self.meterbar_group)
        self.colortreshold2_spin.setObjectName(u"colortreshold2_spin")
        self.colortreshold2_spin.setMinimum(0)
        self.colortreshold2_spin.setMaximum(2147483647)
        self.colortreshold2_spin.setValue(0)

        self.meterbar_form.setWidget(4, QFormLayout.FieldRole, self.colortreshold2_spin)

        self.color2_lbl = QLabel(self.meterbar_group)
        self.color2_lbl.setObjectName(u"color2_lbl")

        self.meterbar_form.setWidget(5, QFormLayout.LabelRole, self.color2_lbl)

        self.color2_spin = QSpinBox(self.meterbar_group)
        self.color2_spin.setObjectName(u"color2_spin")
        self.color2_spin.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.color2_spin.setMaximum(16777215)
        self.color2_spin.setSingleStep(0)
        self.color2_spin.setValue(15228277)
        self.color2_spin.setDisplayIntegerBase(16)

        self.meterbar_form.setWidget(5, QFormLayout.FieldRole, self.color2_spin)

        self.sensorcolor_lbl = QLabel(self.meterbar_group)
        self.sensorcolor_lbl.setObjectName(u"sensorcolor_lbl")

        self.meterbar_form.setWidget(6, QFormLayout.LabelRole, self.sensorcolor_lbl)

        self.sensorcolor_combo = QComboBox(self.meterbar_group)
        self.sensorcolor_combo.setObjectName(u"sensorcolor_combo")
        self.sensorcolor_combo.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)

        self.meterbar_form.setWidget(6, QFormLayout.FieldRole, self.sensorcolor_combo)


        self.verticalLayout_12.addLayout(self.meterbar_form)


        self.verticalLayout_11.addWidget(self.meterbar_group)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_11.addItem(self.verticalSpacer)

        self.main_tab.addTab(self.generaltab_widget, "")
        self.sensor_widget = QWidget()
        self.sensor_widget.setObjectName(u"sensor_widget")
        self.verticalLayout_10 = QVBoxLayout(self.sensor_widget)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.top_form = QFormLayout()
        self.top_form.setObjectName(u"top_form")
        self.sensor1_lbl = QLabel(self.sensor_widget)
        self.sensor1_lbl.setObjectName(u"sensor1_lbl")

        self.top_form.setWidget(0, QFormLayout.LabelRole, self.sensor1_lbl)

        self.sensor1_combo = QComboBox(self.sensor_widget)
        self.sensor1_combo.setObjectName(u"sensor1_combo")
        self.sensor1_combo.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)

        self.top_form.setWidget(0, QFormLayout.FieldRole, self.sensor1_combo)

        self.maxval_lbl = QLabel(self.sensor_widget)
        self.maxval_lbl.setObjectName(u"maxval_lbl")

        self.top_form.setWidget(1, QFormLayout.LabelRole, self.maxval_lbl)

        self.maxval_spin = QSpinBox(self.sensor_widget)
        self.maxval_spin.setObjectName(u"maxval_spin")
        self.maxval_spin.setMinimum(1)
        self.maxval_spin.setMaximum(2147483647)
        self.maxval_spin.setValue(100)

        self.top_form.setWidget(1, QFormLayout.FieldRole, self.maxval_spin)

        self.decimals_lbl = QLabel(self.sensor_widget)
        self.decimals_lbl.setObjectName(u"decimals_lbl")

        self.top_form.setWidget(2, QFormLayout.LabelRole, self.decimals_lbl)

        self.decimals_spin = QSpinBox(self.sensor_widget)
        self.decimals_spin.setObjectName(u"decimals_spin")
        self.decimals_spin.setMaximum(6)

        self.top_form.setWidget(2, QFormLayout.FieldRole, self.decimals_spin)

        self.sensor1tresholdA_lbl = QLabel(self.sensor_widget)
        self.sensor1tresholdA_lbl.setObjectName(u"sensor1tresholdA_lbl")

        self.top_form.setWidget(3, QFormLayout.LabelRole, self.sensor1tresholdA_lbl)

        self.sensor1tresholdA_spin = QSpinBox(self.sensor_widget)
        self.sensor1tresholdA_spin.setObjectName(u"sensor1tresholdA_spin")
        self.sensor1tresholdA_spin.setMinimum(0)
        self.sensor1tresholdA_spin.setMaximum(2147483647)
        self.sensor1tresholdA_spin.setValue(0)

        self.top_form.setWidget(3, QFormLayout.FieldRole, self.sensor1tresholdA_spin)


        self.verticalLayout_10.addLayout(self.top_form)

        self.sensor2_group = QGroupBox(self.sensor_widget)
        self.sensor2_group.setObjectName(u"sensor2_group")
        self.sensor2_group.setCheckable(True)
        self.sensor2_group.setChecked(False)
        self.verticalLayout_5 = QVBoxLayout(self.sensor2_group)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.sensor2_form = QFormLayout()
        self.sensor2_form.setObjectName(u"sensor2_form")
        self.sensor2_lbl = QLabel(self.sensor2_group)
        self.sensor2_lbl.setObjectName(u"sensor2_lbl")

        self.sensor2_form.setWidget(0, QFormLayout.LabelRole, self.sensor2_lbl)

        self.sensor2_combo = QComboBox(self.sensor2_group)
        self.sensor2_combo.setObjectName(u"sensor2_combo")
        self.sensor2_combo.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)

        self.sensor2_form.setWidget(0, QFormLayout.FieldRole, self.sensor2_combo)

        self.sensor2tresholdA_lbl = QLabel(self.sensor2_group)
        self.sensor2tresholdA_lbl.setObjectName(u"sensor2tresholdA_lbl")

        self.sensor2_form.setWidget(1, QFormLayout.LabelRole, self.sensor2tresholdA_lbl)

        self.sensor2tresholdA_spin = QSpinBox(self.sensor2_group)
        self.sensor2tresholdA_spin.setObjectName(u"sensor2tresholdA_spin")
        self.sensor2tresholdA_spin.setMinimum(0)
        self.sensor2tresholdA_spin.setMaximum(2147483647)
        self.sensor2tresholdA_spin.setValue(0)

        self.sensor2_form.setWidget(1, QFormLayout.FieldRole, self.sensor2tresholdA_spin)


        self.verticalLayout_5.addLayout(self.sensor2_form)


        self.verticalLayout_10.addWidget(self.sensor2_group)

        self.sensorP_group = QGroupBox(self.sensor_widget)
        self.sensorP_group.setObjectName(u"sensorP_group")
        self.sensorP_group.setCheckable(True)
        self.sensorP_group.setChecked(False)
        self.verticalLayout_6 = QVBoxLayout(self.sensorP_group)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.sensorP_form = QFormLayout()
        self.sensorP_form.setObjectName(u"sensorP_form")
        self.panelsensor_lbl = QLabel(self.sensorP_group)
        self.panelsensor_lbl.setObjectName(u"panelsensor_lbl")

        self.sensorP_form.setWidget(0, QFormLayout.LabelRole, self.panelsensor_lbl)

        self.panelsensor_combo = QComboBox(self.sensorP_group)
        self.panelsensor_combo.setObjectName(u"panelsensor_combo")
        self.panelsensor_combo.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)

        self.sensorP_form.setWidget(0, QFormLayout.FieldRole, self.panelsensor_combo)

        self.panelformat_lbl = QLabel(self.sensorP_group)
        self.panelformat_lbl.setObjectName(u"panelformat_lbl")

        self.sensorP_form.setWidget(1, QFormLayout.LabelRole, self.panelformat_lbl)

        self.panelformat_le = QLineEdit(self.sensorP_group)
        self.panelformat_le.setObjectName(u"panelformat_le")
        self.panelformat_le.setMaxLength(64)

        self.sensorP_form.setWidget(1, QFormLayout.FieldRole, self.panelformat_le)

        self.paneltresholdA_lbl = QLabel(self.sensorP_group)
        self.paneltresholdA_lbl.setObjectName(u"paneltresholdA_lbl")

        self.sensorP_form.setWidget(2, QFormLayout.LabelRole, self.paneltresholdA_lbl)

        self.paneltresholdA_spin = QSpinBox(self.sensorP_group)
        self.paneltresholdA_spin.setObjectName(u"paneltresholdA_spin")
        self.paneltresholdA_spin.setMinimum(0)
        self.paneltresholdA_spin.setMaximum(2147483647)
        self.paneltresholdA_spin.setValue(1)

        self.sensorP_form.setWidget(2, QFormLayout.FieldRole, self.paneltresholdA_spin)


        self.verticalLayout_6.addLayout(self.sensorP_form)


        self.verticalLayout_10.addWidget(self.sensorP_group)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_10.addItem(self.verticalSpacer_2)

        self.main_tab.addTab(self.sensor_widget, "")

        self.verticalLayout.addWidget(self.main_tab)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.export_btn = QPushButton(MeterOptions)
        self.export_btn.setObjectName(u"export_btn")

        self.horizontalLayout.addWidget(self.export_btn)

        self.import_btn = QPushButton(MeterOptions)
        self.import_btn.setObjectName(u"import_btn")

        self.horizontalLayout.addWidget(self.import_btn)

        self.defaults_btn = QPushButton(MeterOptions)
        self.defaults_btn.setObjectName(u"defaults_btn")

        self.horizontalLayout.addWidget(self.defaults_btn)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.save_btn = QPushButton(MeterOptions)
        self.save_btn.setObjectName(u"save_btn")

        self.horizontalLayout.addWidget(self.save_btn)

        self.horizontalLayout.setStretch(3, 1)

        self.verticalLayout.addLayout(self.horizontalLayout)


        self.retranslateUi(MeterOptions)

        self.main_tab.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MeterOptions)
    # setupUi

    def retranslateUi(self, MeterOptions):
        MeterOptions.setWindowTitle(QCoreApplication.translate("MeterOptions", u"Meter Options", None))
#if QT_CONFIG(tooltip)
        self.timeout_lbl.setToolTip(QCoreApplication.translate("MeterOptions", u"The timeout after which the meter is hidden.", None))
#endif // QT_CONFIG(tooltip)
        self.timeout_lbl.setText(QCoreApplication.translate("MeterOptions", u"Timeout", None))
        self.timeout_ms_lbl.setText(QCoreApplication.translate("MeterOptions", u"ms", None))
#if QT_CONFIG(tooltip)
        self.sensorwake_lbl.setToolTip(QCoreApplication.translate("MeterOptions", u"If this sensor is above its activation treshold, reset timeout and show meter.", None))
#endif // QT_CONFIG(tooltip)
        self.sensorwake_lbl.setText(QCoreApplication.translate("MeterOptions", u"Sensor driving wakeup", None))
#if QT_CONFIG(tooltip)
        self.format_lbl.setToolTip(QCoreApplication.translate("MeterOptions", u"C-style format string for the label next to the meter. Should contain exactly 1 integer format specifier (e.g., %d, %u, %x, ...). or at most 2 when a secondary sensor is used. The first argument is always the primary sensor, and the second the secondary sensor. You can use %1$d and %2$d to mix the primary and secondary sensor in different orders.", None))
#endif // QT_CONFIG(tooltip)
        self.format_lbl.setText(QCoreApplication.translate("MeterOptions", u"Format string", None))
        self.format_le.setText(QCoreApplication.translate("MeterOptions", u"%d", None))
#if QT_CONFIG(tooltip)
        self.weak_check.setToolTip(QCoreApplication.translate("MeterOptions", u"Weak meters are automatically hidden when all the currently shown meters on the screen are \n"
"weak.", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(whatsthis)
        self.weak_check.setWhatsThis("")
#endif // QT_CONFIG(whatsthis)
        self.weak_check.setText(QCoreApplication.translate("MeterOptions", u"Weak", None))
        self.meterbar_group.setTitle(QCoreApplication.translate("MeterOptions", u"Meter Bar", None))
#if QT_CONFIG(tooltip)
        self.meterlabel_lbl.setToolTip(QCoreApplication.translate("MeterOptions", u"Label to display inside the meter bar.", None))
#endif // QT_CONFIG(tooltip)
        self.meterlabel_lbl.setText(QCoreApplication.translate("MeterOptions", u"Meter label", None))
        self.meterlabel_le.setText("")
#if QT_CONFIG(tooltip)
        self.color0_lbl.setToolTip(QCoreApplication.translate("MeterOptions", u"Meter bar color when sensor value < warning treshold.", None))
#endif // QT_CONFIG(tooltip)
        self.color0_lbl.setText(QCoreApplication.translate("MeterOptions", u"Base color", None))
        self.color0_spin.setPrefix(QCoreApplication.translate("MeterOptions", u"0x", None))
#if QT_CONFIG(tooltip)
        self.colortreshold1_lbl.setToolTip(QCoreApplication.translate("MeterOptions", u"Write 0 to disable.", None))
#endif // QT_CONFIG(tooltip)
        self.colortreshold1_lbl.setText(QCoreApplication.translate("MeterOptions", u"Warning treshold", None))
#if QT_CONFIG(tooltip)
        self.color1_lbl.setToolTip(QCoreApplication.translate("MeterOptions", u"Meter bar color when warning treshold < sensor value < alert treshold.", None))
#endif // QT_CONFIG(tooltip)
        self.color1_lbl.setText(QCoreApplication.translate("MeterOptions", u"Warning color", None))
        self.color1_spin.setPrefix(QCoreApplication.translate("MeterOptions", u"0x", None))
#if QT_CONFIG(tooltip)
        self.colortreshold2_lbl.setToolTip(QCoreApplication.translate("MeterOptions", u"Write 0 to disable.", None))
#endif // QT_CONFIG(tooltip)
        self.colortreshold2_lbl.setText(QCoreApplication.translate("MeterOptions", u"Alert treshold", None))
#if QT_CONFIG(tooltip)
        self.color2_lbl.setToolTip(QCoreApplication.translate("MeterOptions", u"Meter bar color when sensor value > alert treshold.", None))
#endif // QT_CONFIG(tooltip)
        self.color2_lbl.setText(QCoreApplication.translate("MeterOptions", u"Alert color", None))
        self.color2_spin.setPrefix(QCoreApplication.translate("MeterOptions", u"0x", None))
#if QT_CONFIG(tooltip)
        self.sensorcolor_lbl.setToolTip(QCoreApplication.translate("MeterOptions", u"The sensor used to choose the colors. Note: the meter bar fill percentage is always derived from the primary sensor.", None))
#endif // QT_CONFIG(tooltip)
        self.sensorcolor_lbl.setText(QCoreApplication.translate("MeterOptions", u"Sensor driving colors", None))
        self.main_tab.setTabText(self.main_tab.indexOf(self.generaltab_widget), QCoreApplication.translate("MeterOptions", u"General", None))
#if QT_CONFIG(tooltip)
        self.sensor1_lbl.setToolTip(QCoreApplication.translate("MeterOptions", u"The sensor to use to derive the meter bar fill percentage.", None))
#endif // QT_CONFIG(tooltip)
        self.sensor1_lbl.setText(QCoreApplication.translate("MeterOptions", u"Primary sensor", None))
#if QT_CONFIG(tooltip)
        self.maxval_lbl.setToolTip(QCoreApplication.translate("MeterOptions", u"The value that denotes a 100% filled bar.", None))
#endif // QT_CONFIG(tooltip)
        self.maxval_lbl.setText(QCoreApplication.translate("MeterOptions", u"Max Value", None))
#if QT_CONFIG(tooltip)
        self.decimals_lbl.setToolTip(QCoreApplication.translate("MeterOptions", u"Number of decimals to transmit.", None))
#endif // QT_CONFIG(tooltip)
        self.decimals_lbl.setText(QCoreApplication.translate("MeterOptions", u"Decimals", None))
#if QT_CONFIG(tooltip)
        self.sensor1tresholdA_lbl.setToolTip(QCoreApplication.translate("MeterOptions", u"If the value transmitted is below this value for more of the timeout duration, the meter will be hidden.", None))
#endif // QT_CONFIG(tooltip)
        self.sensor1tresholdA_lbl.setText(QCoreApplication.translate("MeterOptions", u"Activatation treshold", None))
#if QT_CONFIG(tooltip)
        self.sensor2_group.setToolTip(QCoreApplication.translate("MeterOptions", u"Sample a secondary sensor that can either be used in the format string or to change the color of the meter bar.", None))
#endif // QT_CONFIG(tooltip)
        self.sensor2_group.setTitle(QCoreApplication.translate("MeterOptions", u"Use secondary sensor", None))
#if QT_CONFIG(tooltip)
        self.sensor2_lbl.setToolTip(QCoreApplication.translate("MeterOptions", u"The secondary sensor.", None))
#endif // QT_CONFIG(tooltip)
        self.sensor2_lbl.setText(QCoreApplication.translate("MeterOptions", u"Secondary sensor", None))
#if QT_CONFIG(tooltip)
        self.sensor2tresholdA_lbl.setToolTip(QCoreApplication.translate("MeterOptions", u"If the value transmitted is below this value for more of the timeout duration, the meter will be hidden.", None))
#endif // QT_CONFIG(tooltip)
        self.sensor2tresholdA_lbl.setText(QCoreApplication.translate("MeterOptions", u"Activation treshold", None))
#if QT_CONFIG(tooltip)
        self.sensorP_group.setToolTip(QCoreApplication.translate("MeterOptions", u"Read a different sensor and show this value on the panel.", None))
#endif // QT_CONFIG(tooltip)
        self.sensorP_group.setTitle(QCoreApplication.translate("MeterOptions", u"Show a sensor on the panel", None))
        self.panelsensor_lbl.setText(QCoreApplication.translate("MeterOptions", u"Sensor to show on panel", None))
#if QT_CONFIG(tooltip)
        self.panelformat_lbl.setToolTip(QCoreApplication.translate("MeterOptions", u"The format string to use for the panel text. At most 1 argument should be used.", None))
#endif // QT_CONFIG(tooltip)
        self.panelformat_lbl.setText(QCoreApplication.translate("MeterOptions", u"Panel format string", None))
        self.panelformat_le.setText(QCoreApplication.translate("MeterOptions", u"%d", None))
#if QT_CONFIG(tooltip)
        self.paneltresholdA_lbl.setToolTip(QCoreApplication.translate("MeterOptions", u"Only update the panel when the sensor of above (or equal) this value.", None))
#endif // QT_CONFIG(tooltip)
        self.paneltresholdA_lbl.setText(QCoreApplication.translate("MeterOptions", u"Panel activation treshold", None))
        self.main_tab.setTabText(self.main_tab.indexOf(self.sensor_widget), QCoreApplication.translate("MeterOptions", u"Sensor", None))
        self.export_btn.setText(QCoreApplication.translate("MeterOptions", u"Export", None))
        self.import_btn.setText(QCoreApplication.translate("MeterOptions", u"Import", None))
        self.defaults_btn.setText(QCoreApplication.translate("MeterOptions", u"Reset Defaults", None))
        self.save_btn.setText(QCoreApplication.translate("MeterOptions", u"Save", None))
    # retranslateUi

