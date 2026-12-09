"""
@file

@brief Handles data persistency with Qt functions

Copyright 2026 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

from PySide6.QtCore import QCoreApplication, QSettings

import serial
import json

import logging
logger = logging.getLogger(__name__)

QCoreApplication.setOrganizationName("MiniMonitor")
QCoreApplication.setApplicationName("MiniMonitorConnector")

# this also defines the settings defaults

settings_defaults = {
    # hidden settings
    "address":          "http://minimonitor.local",
    "port":             "",
    "mode":             -1,
    "sharingEnabled":   False,
    "sensor_config":    [],
    "hid_config":       [],
    # general settings
    "general/period":   3000,
    # serial settings
    "serial/baudrate":  9600,
    "serial/bytesize":  serial.EIGHTBITS,
    "serial/stopbits":  serial.STOPBITS_ONE,
    "serial/parity":    serial.PARITY_NONE,
    "serial/rtscts":    False,
    "serial/dsrdtr":    False,
}

settings = dict(settings_defaults)

__qsettings = QSettings()
#__qsettings.clear()

def persist():
    logger.info("Storing settings into persistent storage")
    for key in settings.keys():
        #__qsettings.setValue(key, settings_to_str(key, settings[key]))
        __qsettings.setValue(key, __settings_to_qsettings(key, settings[key]))

def fetch():
    logger.info("Retrieving settings from persistent storage")
    for key in settings.keys():
        saved = __qsettings.value(key)
        if saved:
            logger.debug("%s=%s", key, str(saved))
            #settings[key] = str_to_settings(key, saved)
            settings[key] = __qsettings_to_settings(key, saved)

def reset():
    __qsettings.clear()


settings_to_str_dict = {
    "serial/bytesize": {
        serial.FIVEBITS: "5 bits",
        serial.SIXBITS: "6 bits",
        serial.SEVENBITS: "7 bits",
        serial.EIGHTBITS: "8 bits",
    },
    "serial/parity": {
        serial.PARITY_NONE: "None",
        serial.PARITY_EVEN: "Even",
        serial.PARITY_ODD: "Odd",
        serial.PARITY_MARK: "Mark",
        serial.PARITY_SPACE: "Space",
    },
    "serial/stopbits": {
        serial.STOPBITS_ONE: "1",
        serial.STOPBITS_ONE_POINT_FIVE: "1.5",
        serial.STOPBITS_TWO: "2",
    }
}

str_to_settings_dict = {
    "serial/bytesize": {
        "5 bits" : serial.FIVEBITS,
        "6 bits" : serial.SIXBITS,
        "7 bits" : serial.SEVENBITS,
        "8 bits" : serial.EIGHTBITS,
    },
    "serial/parity": {
        "None" : serial.PARITY_NONE,
        "Even" : serial.PARITY_EVEN,
        "Odd" : serial.PARITY_ODD,
        "Mark" : serial.PARITY_MARK,
        "Space" : serial.PARITY_SPACE,
    },
    "serial/stopbits": {
        "1" : serial.STOPBITS_ONE,
        "1.5" : serial.STOPBITS_ONE_POINT_FIVE,
        "2" : serial.STOPBITS_TWO,
    }
}

def settings_to_str(key, value):
    if key in {"sharingEnabled", "serial/rtscts", "serial/dsrdtr"}:
        return "1" if value else ""
    elif key in {"serial/bytesize", "serial/stopbits", "serial/parity"}:
        return settings_to_str_dict[key][value]
    elif key == "sensor_config" or key == "hid_config":
        return json.dumps(value)
    else:
        return str(value)

def str_to_settings(key, value):
    if key in {"sharingEnabled", "serial/rtscts", "serial/dsrdtr"}:
        return True if value == "1" else False
    elif key in {"serial/bytesize", "serial/stopbits", "serial/parity"}:
        return  str_to_settings_dict[key][value]
    elif key in {"mode", "general/period", "general/skiptotaldram", "serial/baudrate"}:
        return int(value)
    elif key == "sensor_config" or key == "hid_config":
        return json.loads(value)
    else:
        return str(value)

def __settings_to_qsettings(key, value):
    # handle special cases here
    return settings_to_str(key, value)

def __qsettings_to_settings(key, value):
    # handle special cases here
    return str_to_settings(key, value)