"""
@file meterwidget.py

@brief Complete Qt designer generated class for the about form

Copyright 2026 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

from PySide6.QtCore import QObject, QEvent, Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QWidget

from minimonitorconnector.gui import __meterwidget_base as meterwidget_base
from minimonitorconnector.res import icons
from minimonitorconnector.gui import settings, icon_accent, meteroptform

import logging
logger = logging.getLogger(__name__)

class MeterWidget(QWidget, meterwidget_base.Ui_Meter):

    class MouseWheelWidgetAdjustmentGuard(QObject):
        # credit: https://stackoverflow.com/a/61274630
        def __init__(self, parent: QObject):
            super().__init__(parent)
        def eventFilter(self, o: QObject, e: QEvent) -> bool:
            widget: QWidget = o
            if e.type() == QEvent.Wheel and not widget.hasFocus():
                e.ignore()
                return True
            return super().eventFilter(o, e)
    
    def __init__(self, index, sensor_list, *a, **b):
        super().__init__(*a, **b)
        self.index = index
        self.sensor_list = sensor_list
        self.setupUi()

    def setupUi(self):
        super().setupUi(self)

        icon = icon_accent.IconAccent(icons.ICON_CONFIG)
        self.actionconfig.setIcon(icon)

        #icon = icon_accent.IconAccent(icons.ICON_REMOVE)
        icon = QIcon(icons.ICON_REMOVE)
        self.actionremove.setIcon(icon)

        self.options_btn.setDefaultAction(self.actionconfig)
        self.delete_btn.setDefaultAction(self.actionremove)

        self.sensor_combo.addItems(self.sensor_list)
        self.sensor_combo.setCurrentIndex(0)
        self.sensor_combo.activated.emit(0)
        self.sensor_combo.setFocusPolicy(Qt.StrongFocus)
        self.sensor_combo.installEventFilter(self.MouseWheelWidgetAdjustmentGuard(self.sensor_combo))
        longest_name_len = max(len(i) for i in self.sensor_list)
        self.sensor_combo.setStyleSheet("QComboBox QAbstractItemView { min-width: %dem; }" % (longest_name_len/2.25))
    
        self.meterenabled_check.setText("Meter %d" % self.index)
        self.meterenabled_check.stateChanged.connect(self.meterenabled_check_changed)
        self.meterenabled_check.stateChanged.emit(1)

    def meterenabled_check_changed(self):
        e = self.meterenabled_check.isChecked()
        self.label_le.setEnabled(e)
        self.label_lbl.setEnabled(e)
        self.sensor_combo.setEnabled(e)
        self.sensor_lbl.setEnabled(e)
        self.options_btn.setEnabled(e)

    def get_sensor(self):
        return self.sensor_combo.currentText()

    def set_sensor(self, value):
        self.sensor_combo.setCurrentText(value)
        self.sensor_combo.activated.emit(0)
    
    
class MeterCache():

    class __MeterCacheEntry():
        def __init__(self):
            self.widget = None
            self.form = None
            self.shown = False

    def __init__(self, parent, sensor_list):
        self.meter = list()
        self.parent = parent
        self.sensor_list = sensor_list

    def create_meter(self) -> int:
        index = len(self.meter)
        for i, m in enumerate(self.meter):
            if not m.shown:
                index = i
                break

        self.create_meter_at_index(index)

        return index

    def create_meter_at_index(self, index):
        while True:
            if index < 0:
                return
            if index < len(self.meter):
                # already created
                self.meter[index].widget.show()
                break
            elif index == len(self.meter):
                # first time creation
                self.meter.append(self.__MeterCacheEntry())
                w = MeterWidget(index, self.sensor_list, parent=self.parent)
                self.parent.layout().addWidget(w)
                w.actionremove.triggered.connect(lambda obj: self.remove_meter(index))
                w.actionconfig.triggered.connect(lambda obj: self.show_form(index))
                self.meter[index].widget = w
                self.meter[index].form = meteroptform.MeterOptForm(self.sensor_list)
                break
            else:
                self.create_meter_at_index(index - 1)
                continue

        self.meter[index].shown = True


    def remove_meter(self, index):
        if index < len(self.meter):
            self.meter[index].widget.hide()
            self.meter[index].shown = False
    
    def show_form(self, index):
        if index < len(self.meter):
            # if self.meter[index].form is None:
            #     # first time -> create new form
            #     self.meter[index].form = 
            self.meter[index].form.sensor1_combo.setCurrentIndex(self.meter[index].widget.sensor_combo.currentIndex())
            self.meter[index].form.meterlabel_le.setText(self.meter[index].widget.label_le.text())
            if self.meter[index].form.exec():
                pass
            self.meter[index].widget.sensor_combo.setCurrentIndex(self.meter[index].form.sensor1_combo.currentIndex())
            self.meter[index].widget.label_le.setText(self.meter[index].form.meterlabel_le.text())

    def get_sensor(self, index):
        if index < len(self.meter):
            out = str(self.meter[index].widget.get_sensor())
            if out != "Disabled":
                second = self.meter[index].form.get_sensor()
                if second is not None:
                    out += "+" + second
            return out
        else:
            return None
    
    def get_sensor_list(self, conf):
        sensors = set()
        
        def __sensor_try_add(m, s):
            if s in m:
                if "enabled" in m[s]:
                    if m[s]["enabled"]:
                        if "name" in m[s]:
                            if m[s]["name"] in self.sensor_list:
                                return m[s]["name"]
                            else:
                                logger.warn(f"This sensor is unknown: {m[s]['name']}")
                    else:
                        return None
            logger.warn(f"Cannot parse config: {m}")
            return None
                
        for m in conf:
            try:
                enabled = m["enabled"]
            except KeyError as e:
                logger.warn(f"Cannot parse config entry {str(e)}: {m}")
                continue
            
            if enabled:
                s1 = __sensor_try_add(m, "sensor1")
                s2 = __sensor_try_add(m, "sensor2")
                sp = __sensor_try_add(m, "sensorP")
                if s1 is not None:
                    sensors.add(s1)
                if s2 is not None:
                    sensors.add(s2)
                if sp is not None:
                    sensors.add(sp)
        
        return sensors

    
    def get_config_as_dict(self, index):
        if self.meter[index].widget.meterenabled_check.isChecked():
            conf = self.meter[index].form.get_config_as_dict()
            conf["sensor1"]["name"] = self.meter[index].widget.sensor_combo.currentText()
            conf["meter_label"] = self.meter[index].widget.label_le.text()
            conf["enabled"] = True
        else:
            conf = {"enabled": False}
        return conf

    def copy_to_settings(self):

        cur_conf = [self.get_config_as_dict(i) for i in range(len(self.meter))]

        # remove trailing hidden meters
        i = len(self) - 1
        while not self.meter[i].shown and i >= 0:
            cur_conf.pop(i)
            i -= 1

        settings.settings["sensor_config"] = cur_conf

    def copy_from_settings(self):
        conf = settings.settings["sensor_config"]
        for i, mconf in enumerate(conf):
            self.create_meter_at_index(i)
            if mconf["enabled"]:
                try:
                    self.meter[i].widget.meterenabled_check.setChecked(True)
                    self.meter[i].widget.sensor_combo.setCurrentText(mconf["sensor1"]["name"])
                    self.meter[i].widget.label_le.setText(mconf["meter_label"])
                    self.meter[i].form.set_config_from_dict(mconf)
                    continue
                except KeyError as e:
                    logger.warn(f"Cannot parse config entry {str(e)}: {mconf}")
            # disabled or try failed
            self.meter[i].widget.meterenabled_check.setChecked(False)
            self.meter[i].widget.meterenabled_check.stateChanged.emit(0)

    def __len__(self):
        return len(self.meter)