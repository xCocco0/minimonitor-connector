"""
@file

@brief Complete Qt designer generated class for the HID-control widget

Copyright 2026 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

from PySide6.QtCore import QObject, QEvent, Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QWidget

from minimonitorconnector.gui import __hidwidget_base as hidwidget_base
from minimonitorconnector.res import icons
from minimonitorconnector.gui import settings, icon_accent, hidoptform

import logging
logger = logging.getLogger(__name__)

class HIDWidget(QWidget, hidwidget_base.Ui_HIDControl):
    
    def __init__(self, index, *a, **b):
        super().__init__(*a, **b)
        self.index = index
        self.setupUi()

    def setupUi(self):
        super().setupUi(self)

        self.macro_lbl.setText("Macro %d" % self.index)
                               
        icon = icon_accent.IconAccent(icons.ICON_CONFIG)
        self.actionconfig.setIcon(icon)
        self.options_btn.setDefaultAction(self.actionconfig)

        icon = QIcon(icons.ICON_REMOVE)
        self.actionremove.setIcon(icon)
        self.delete_btn.setDefaultAction(self.actionremove)

    def set_macro(self, value):
        self.macro_le.setText(value)
    
    
class ControlCache():

    class __ControlCacheEntry():
        def __init__(self):
            self.widget = None
            self.form = None
            self.shown = False

    def __init__(self, parent):
        self.control = list()
        self.parent = parent

    def create_control(self) -> int:
        index = len(self.control)
        for i, m in enumerate(self.control):
            if not m.shown:
                index = i
                break

        self.create_control_at_index(index)

        return index

    def create_control_at_index(self, index):
        while True:
            if index < 0:
                return
            if index < len(self.control):
                # already created
                self.control[index].widget.show()
                break
            elif index == len(self.control):
                # first time creation
                self.control.append(self.__ControlCacheEntry())
                w = HIDWidget(index, parent=self.parent)
                self.parent.layout().addWidget(w)
                w.actionremove.triggered.connect(lambda obj: self.remove_control(index))
                w.actionconfig.triggered.connect(lambda obj: self.show_form(index))
                self.control[index].widget = w
                self.control[index].form = hidoptform.HIDOptForm()
                break
            else:
                self.create_control_at_index(index - 1)
                continue

        self.control[index].shown = True


    def remove_control(self, index):
        if index < len(self.control):
            self.control[index].widget.hide()
            self.control[index].shown = False

    def __brief_macro(self, conf):
        macro = ""
        btype = conf.get("type", -1)
        if btype == hidoptform.HIDOptForm.SINGLE_BUTTON:
            # single click
            d = conf.get("bsingle", {})
            macro = d.get("macro", "")

        elif btype == hidoptform.HIDOptForm.MATRIX_BUTTON:
            # matrix
            d = conf.get("bmatrix", {})
            macro = d.get("macros", [""])[0]
            num = len(d.get("macros", []))
            if num > 1:
                macro = f"{macro} and {num} others"

        elif btype == hidoptform.HIDOptForm.TOUCHPAD_BUTTON:
            # touchpad
            macro = "Touchpad"

        return macro

    def show_form(self, index):
        if index < len(self.control):
            form = self.control[index].form
            if form.exec():
                pass

            macro = self.__brief_macro(form.get_config_as_dict())
            self.control[index].widget.macro_le.setText(macro)
    
    def get_config_as_dict(self, index):
        conf = self.control[index].form.get_config_as_dict()
        return conf

    def copy_to_settings(self):

        cur_conf = [self.get_config_as_dict(i) for i in range(len(self.control))]

        # remove trailing hidden controls
        i = len(self) - 1
        while not self.control[i].shown and i >= 0:
            cur_conf.pop(i)
            i -= 1

        settings.settings["hid_config"] = cur_conf

    def copy_from_settings(self):
        conf = settings.settings["hid_config"]
        for i, mconf in enumerate(conf):
            self.create_control_at_index(i)
            try:
                self.control[i].form.set_config_from_dict(mconf)
                self.control[i].widget.macro_le.setText(self.__brief_macro(mconf))
                continue
            except KeyError as e:
                logger.warning(f"Cannot parse config entry {str(e)}: {mconf}")

    def __len__(self):
        return len(self.control)