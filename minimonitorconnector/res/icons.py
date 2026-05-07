"""
@file icons.py

@brief Simple interface for using the icons.

Copyright 2026 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

from os import path

__ICON_PREFIX=[path.dirname(path.realpath(__file__)), "icons"]

ICON_APP      = path.join(*__ICON_PREFIX, "app.png")
#Vectors and icons by <a href="https://www.figma.com/community/file/1166831539721848736?ref=svgrepo.com" target="_blank">Solar Icons</a> in CC Attribution License via <a href="https://www.svgrepo.com/" target="_blank">SVG Repo</a>
ICON_STOP     = path.join(*__ICON_PREFIX, "pause.svg") 
ICON_START    = path.join(*__ICON_PREFIX, "play.svg")
ICON_REBOOT   = path.join(*__ICON_PREFIX, "reboot.svg")
ICON_SNTP     = path.join(*__ICON_PREFIX, "sntp.svg")
ICON_SETWIFI  = path.join(*__ICON_PREFIX, "wifiset.svg")
ICON_SETTINGS = path.join(*__ICON_PREFIX, "settings.svg")
ICON_ABOUT    = path.join(*__ICON_PREFIX, "info.svg")
ICON_HOSTNAME = path.join(*__ICON_PREFIX, "hostname.svg")
ICON_ADD      = path.join(*__ICON_PREFIX, "plus.svg")
ICON_REMOVE   = path.join(*__ICON_PREFIX, "cross.svg")
ICON_CONFIG   = path.join(*__ICON_PREFIX, "pen.svg")
ICON_ENVVAR   = path.join(*__ICON_PREFIX, "document.svg")
ICON_FLASH   = path.join(*__ICON_PREFIX, "flash.svg")
