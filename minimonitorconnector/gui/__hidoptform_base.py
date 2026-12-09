# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'HIDOptionsDialogylkaZs.ui'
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
from PySide6.QtWidgets import (QAbstractScrollArea, QApplication, QComboBox, QFormLayout,
    QFrame, QGroupBox, QHBoxLayout, QHeaderView,
    QLabel, QLayout, QLineEdit, QPushButton,
    QSizePolicy, QSpacerItem, QSpinBox, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_HIDOptionsForm(object):
    def setupUi(self, HIDOptionsForm):
        if not HIDOptionsForm.objectName():
            HIDOptionsForm.setObjectName(u"HIDOptionsForm")
        HIDOptionsForm.resize(375, 300)
        self.verticalLayout = QVBoxLayout(HIDOptionsForm)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setSizeConstraint(QLayout.SetMinimumSize)
        self.verticalLayout.setContentsMargins(0, 4, 0, 4)
        self.main_frame = QFrame(HIDOptionsForm)
        self.main_frame.setObjectName(u"main_frame")
        self.verticalLayout_3 = QVBoxLayout(self.main_frame)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.header_layout = QHBoxLayout()
        self.header_layout.setObjectName(u"header_layout")
        self.controltype_lbl = QLabel(self.main_frame)
        self.controltype_lbl.setObjectName(u"controltype_lbl")

        self.header_layout.addWidget(self.controltype_lbl)

        self.controltype_combo = QComboBox(self.main_frame)
        self.controltype_combo.addItem("")
        self.controltype_combo.addItem("")
        self.controltype_combo.addItem("")
        self.controltype_combo.setObjectName(u"controltype_combo")

        self.header_layout.addWidget(self.controltype_combo)

        self.header_layout.setStretch(1, 1)

        self.verticalLayout_3.addLayout(self.header_layout)

        self.bsingle_group = QGroupBox(self.main_frame)
        self.bsingle_group.setObjectName(u"bsingle_group")
        self.verticalLayout_2 = QVBoxLayout(self.bsingle_group)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.formLayout_3 = QFormLayout()
        self.formLayout_3.setObjectName(u"formLayout_3")
        self.bsingle_macro_lbl = QLabel(self.bsingle_group)
        self.bsingle_macro_lbl.setObjectName(u"bsingle_macro_lbl")

        self.formLayout_3.setWidget(0, QFormLayout.LabelRole, self.bsingle_macro_lbl)

        self.bsingle_macro_le = QLineEdit(self.bsingle_group)
        self.bsingle_macro_le.setObjectName(u"bsingle_macro_le")

        self.formLayout_3.setWidget(0, QFormLayout.FieldRole, self.bsingle_macro_le)

        self.bsingle_iconname_lbl = QLabel(self.bsingle_group)
        self.bsingle_iconname_lbl.setObjectName(u"bsingle_iconname_lbl")

        self.formLayout_3.setWidget(1, QFormLayout.LabelRole, self.bsingle_iconname_lbl)

        self.bsingle_iconname_le = QLineEdit(self.bsingle_group)
        self.bsingle_iconname_le.setObjectName(u"bsingle_iconname_le")

        self.formLayout_3.setWidget(1, QFormLayout.FieldRole, self.bsingle_iconname_le)

        self.bsingle_behaviour_lbl = QLabel(self.bsingle_group)
        self.bsingle_behaviour_lbl.setObjectName(u"bsingle_behaviour_lbl")

        self.formLayout_3.setWidget(2, QFormLayout.LabelRole, self.bsingle_behaviour_lbl)

        self.bsingle_behaviour_combo = QComboBox(self.bsingle_group)
        self.bsingle_behaviour_combo.addItem("")
        self.bsingle_behaviour_combo.addItem("")
        self.bsingle_behaviour_combo.addItem("")
        self.bsingle_behaviour_combo.setObjectName(u"bsingle_behaviour_combo")

        self.formLayout_3.setWidget(2, QFormLayout.FieldRole, self.bsingle_behaviour_combo)


        self.verticalLayout_2.addLayout(self.formLayout_3)

        self.bsingle_periodic_group = QGroupBox(self.bsingle_group)
        self.bsingle_periodic_group.setObjectName(u"bsingle_periodic_group")
        self.bsingle_periodic_group.setCheckable(True)
        self.formLayout_2 = QFormLayout(self.bsingle_periodic_group)
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.bsingle_period_lbl = QLabel(self.bsingle_periodic_group)
        self.bsingle_period_lbl.setObjectName(u"bsingle_period_lbl")

        self.formLayout_2.setWidget(0, QFormLayout.LabelRole, self.bsingle_period_lbl)

        self.bsingle_period_spin = QSpinBox(self.bsingle_periodic_group)
        self.bsingle_period_spin.setObjectName(u"bsingle_period_spin")
        self.bsingle_period_spin.setMaximum(999999)
        self.bsingle_period_spin.setSingleStep(100)

        self.formLayout_2.setWidget(0, QFormLayout.FieldRole, self.bsingle_period_spin)

        self.bsingle_jitter_lbl = QLabel(self.bsingle_periodic_group)
        self.bsingle_jitter_lbl.setObjectName(u"bsingle_jitter_lbl")

        self.formLayout_2.setWidget(1, QFormLayout.LabelRole, self.bsingle_jitter_lbl)

        self.bsingle_jitter_spin = QSpinBox(self.bsingle_periodic_group)
        self.bsingle_jitter_spin.setObjectName(u"bsingle_jitter_spin")
        self.bsingle_jitter_spin.setMaximum(999999)
        self.bsingle_jitter_spin.setSingleStep(100)

        self.formLayout_2.setWidget(1, QFormLayout.FieldRole, self.bsingle_jitter_spin)


        self.verticalLayout_2.addWidget(self.bsingle_periodic_group)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer)


        self.verticalLayout_3.addWidget(self.bsingle_group)

        self.bmatrix_group = QGroupBox(self.main_frame)
        self.bmatrix_group.setObjectName(u"bmatrix_group")
        self.verticalLayout_4 = QVBoxLayout(self.bmatrix_group)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.bmatrix_table = QTableWidget(self.bmatrix_group)
        if (self.bmatrix_table.columnCount() < 2):
            self.bmatrix_table.setColumnCount(2)
        __qtablewidgetitem = QTableWidgetItem()
        self.bmatrix_table.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.bmatrix_table.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        if (self.bmatrix_table.rowCount() < 4):
            self.bmatrix_table.setRowCount(4)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.bmatrix_table.setVerticalHeaderItem(0, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.bmatrix_table.setVerticalHeaderItem(1, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.bmatrix_table.setVerticalHeaderItem(2, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.bmatrix_table.setVerticalHeaderItem(3, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.bmatrix_table.setItem(0, 0, __qtablewidgetitem6)
        self.bmatrix_table.setObjectName(u"bmatrix_table")
        sizePolicy = QSizePolicy(QSizePolicy.Minimum, QSizePolicy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.bmatrix_table.sizePolicy().hasHeightForWidth())
        self.bmatrix_table.setSizePolicy(sizePolicy)
        self.bmatrix_table.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.bmatrix_table.setSizeAdjustPolicy(QAbstractScrollArea.AdjustToContentsOnFirstShow)
        self.bmatrix_table.setWordWrap(False)
        self.bmatrix_table.horizontalHeader().setMinimumSectionSize(50)
        self.bmatrix_table.horizontalHeader().setDefaultSectionSize(160)
        self.bmatrix_table.horizontalHeader().setStretchLastSection(True)
        self.bmatrix_table.verticalHeader().setMinimumSectionSize(24)

        self.verticalLayout_4.addWidget(self.bmatrix_table)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer_2)


        self.verticalLayout_3.addWidget(self.bmatrix_group)

        self.touchpad_group = QGroupBox(self.main_frame)
        self.touchpad_group.setObjectName(u"touchpad_group")
        self.formLayout = QFormLayout(self.touchpad_group)
        self.formLayout.setObjectName(u"formLayout")
        self.touchpad_xsens_lbl = QLabel(self.touchpad_group)
        self.touchpad_xsens_lbl.setObjectName(u"touchpad_xsens_lbl")

        self.formLayout.setWidget(0, QFormLayout.LabelRole, self.touchpad_xsens_lbl)

        self.touchpad_xsens_spin = QSpinBox(self.touchpad_group)
        self.touchpad_xsens_spin.setObjectName(u"touchpad_xsens_spin")
        self.touchpad_xsens_spin.setMinimum(1)
        self.touchpad_xsens_spin.setMaximum(2000)
        self.touchpad_xsens_spin.setSingleStep(20)
        self.touchpad_xsens_spin.setValue(20)

        self.formLayout.setWidget(0, QFormLayout.FieldRole, self.touchpad_xsens_spin)

        self.touchpad_ysens_lbl = QLabel(self.touchpad_group)
        self.touchpad_ysens_lbl.setObjectName(u"touchpad_ysens_lbl")

        self.formLayout.setWidget(1, QFormLayout.LabelRole, self.touchpad_ysens_lbl)

        self.touchpad_ysens_spin = QSpinBox(self.touchpad_group)
        self.touchpad_ysens_spin.setObjectName(u"touchpad_ysens_spin")
        self.touchpad_ysens_spin.setMinimum(1)
        self.touchpad_ysens_spin.setMaximum(2000)
        self.touchpad_ysens_spin.setSingleStep(20)
        self.touchpad_ysens_spin.setValue(20)

        self.formLayout.setWidget(1, QFormLayout.FieldRole, self.touchpad_ysens_spin)


        self.verticalLayout_3.addWidget(self.touchpad_group)

        self.footer_layout = QHBoxLayout()
        self.footer_layout.setObjectName(u"footer_layout")
        self.export_btn = QPushButton(self.main_frame)
        self.export_btn.setObjectName(u"export_btn")

        self.footer_layout.addWidget(self.export_btn)

        self.import_btn = QPushButton(self.main_frame)
        self.import_btn.setObjectName(u"import_btn")

        self.footer_layout.addWidget(self.import_btn)

        self.defaults_btn = QPushButton(self.main_frame)
        self.defaults_btn.setObjectName(u"defaults_btn")

        self.footer_layout.addWidget(self.defaults_btn)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.footer_layout.addItem(self.horizontalSpacer)

        self.save_btn = QPushButton(self.main_frame)
        self.save_btn.setObjectName(u"save_btn")
        sizePolicy1 = QSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.save_btn.sizePolicy().hasHeightForWidth())
        self.save_btn.setSizePolicy(sizePolicy1)

        self.footer_layout.addWidget(self.save_btn)


        self.verticalLayout_3.addLayout(self.footer_layout)

        self.verticalLayout_3.setStretch(1, 1)
        self.verticalLayout_3.setStretch(2, 1)
        self.verticalLayout_3.setStretch(3, 1)
        self.touchpad_group.raise_()
        self.bsingle_group.raise_()
        self.bmatrix_group.raise_()

        self.verticalLayout.addWidget(self.main_frame)


        self.retranslateUi(HIDOptionsForm)

        QMetaObject.connectSlotsByName(HIDOptionsForm)
    # setupUi

    def retranslateUi(self, HIDOptionsForm):
        HIDOptionsForm.setWindowTitle(QCoreApplication.translate("HIDOptionsForm", u"Form", None))
        self.controltype_lbl.setText(QCoreApplication.translate("HIDOptionsForm", u"Control type", None))
        self.controltype_combo.setItemText(0, QCoreApplication.translate("HIDOptionsForm", u"Single Button", None))
        self.controltype_combo.setItemText(1, QCoreApplication.translate("HIDOptionsForm", u"Button matrix", None))
        self.controltype_combo.setItemText(2, QCoreApplication.translate("HIDOptionsForm", u"Touchpad", None))

        self.bsingle_group.setTitle(QCoreApplication.translate("HIDOptionsForm", u"Single button configuration", None))
#if QT_CONFIG(tooltip)
        self.bsingle_macro_lbl.setToolTip(QCoreApplication.translate("HIDOptionsForm", u"Plus (+) separated list of keys.", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(whatsthis)
        self.bsingle_macro_lbl.setWhatsThis("")
#endif // QT_CONFIG(whatsthis)
        self.bsingle_macro_lbl.setText(QCoreApplication.translate("HIDOptionsForm", u"Macro", None))
        self.bsingle_iconname_lbl.setText(QCoreApplication.translate("HIDOptionsForm", u"Icon name", None))
        self.bsingle_behaviour_lbl.setText(QCoreApplication.translate("HIDOptionsForm", u"Click behaviour", None))
        self.bsingle_behaviour_combo.setItemText(0, QCoreApplication.translate("HIDOptionsForm", u"Single", None))
        self.bsingle_behaviour_combo.setItemText(1, QCoreApplication.translate("HIDOptionsForm", u"Toggle", None))
        self.bsingle_behaviour_combo.setItemText(2, QCoreApplication.translate("HIDOptionsForm", u"Continuous", None))

        self.bsingle_periodic_group.setTitle(QCoreApplication.translate("HIDOptionsForm", u"Periodic", None))
        self.bsingle_period_lbl.setText(QCoreApplication.translate("HIDOptionsForm", u"Period", None))
        self.bsingle_period_spin.setSuffix(QCoreApplication.translate("HIDOptionsForm", u"ms", None))
        self.bsingle_jitter_lbl.setText(QCoreApplication.translate("HIDOptionsForm", u"Jitter", None))
        self.bsingle_jitter_spin.setSuffix(QCoreApplication.translate("HIDOptionsForm", u"ms", None))
        self.bmatrix_group.setTitle(QCoreApplication.translate("HIDOptionsForm", u"Button matrix configuration", None))
        ___qtablewidgetitem = self.bmatrix_table.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("HIDOptionsForm", u"Macro", None));
        ___qtablewidgetitem1 = self.bmatrix_table.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("HIDOptionsForm", u"Icon name", None));
        ___qtablewidgetitem2 = self.bmatrix_table.verticalHeaderItem(0)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("HIDOptionsForm", u"1", None));
        ___qtablewidgetitem3 = self.bmatrix_table.verticalHeaderItem(1)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("HIDOptionsForm", u"2", None));
        ___qtablewidgetitem4 = self.bmatrix_table.verticalHeaderItem(2)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("HIDOptionsForm", u"3", None));
        ___qtablewidgetitem5 = self.bmatrix_table.verticalHeaderItem(3)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("HIDOptionsForm", u"4", None));

        __sortingEnabled = self.bmatrix_table.isSortingEnabled()
        self.bmatrix_table.setSortingEnabled(False)
        self.bmatrix_table.setSortingEnabled(__sortingEnabled)

        self.touchpad_group.setTitle(QCoreApplication.translate("HIDOptionsForm", u"Touchpad configuration", None))
        self.touchpad_xsens_lbl.setText(QCoreApplication.translate("HIDOptionsForm", u"X Sensitivity", None))
        self.touchpad_ysens_lbl.setText(QCoreApplication.translate("HIDOptionsForm", u"Y Sensitivity", None))
        self.export_btn.setText(QCoreApplication.translate("HIDOptionsForm", u"Export", None))
        self.import_btn.setText(QCoreApplication.translate("HIDOptionsForm", u"Import", None))
        self.defaults_btn.setText(QCoreApplication.translate("HIDOptionsForm", u"Reset Defaults", None))
        self.save_btn.setText(QCoreApplication.translate("HIDOptionsForm", u"Save", None))
    # retranslateUi

