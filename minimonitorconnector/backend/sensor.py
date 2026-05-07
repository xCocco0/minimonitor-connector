"""
@file sensor.py

@brief OS independent sensor import

Copyright 2026 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

from sys import platform

if platform == "win32":
    from minimonitorconnector.backend.sensor_windows import *
elif platform == "linux":
    from minimonitorconnector.backend.sensor_linux import *
