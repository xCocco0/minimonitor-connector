"""
@file __main__.py

@brief Application entry point

Parses input arguments and initializes Qt GUI.

Copyright 2025 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

from PySide6.QtCore import QCoreApplication
from PySide6.QtWidgets import QApplication

import minimonitorconnector

import sys
import os
import argparse
from contextlib import redirect_stdout, redirect_stderr
import logging
logger = logging.getLogger(__name__)

QCoreApplication.setOrganizationName("MiniMonitor")
QCoreApplication.setApplicationName("MiniMonitor Connector")

app = QApplication(sys.argv)

from minimonitorconnector import minimonitor
from minimonitorconnector.gui import settings


def __verbosity_level(v):
    if v == 1:
        return logging.CRITICAL
    elif v == 2:
        return logging.ERROR
    elif v == 3:
        return logging.WARNING
    elif v == 4:
        return logging.INFO
    else: # v >= 4
        return logging.DEBUG

def main():
    
    if sys.stdout is None:
        # if bundled in a windows exe, sys.stdout is None, failing
        # when libs call sys.stdout.write() instead of print()
        nul = open(os.devnull, "w")
        redirect_stdout(nul).__enter__()
        redirect_stderr(nul).__enter__()

    parser = argparse.ArgumentParser(description="MiniMonitor Connector")

    parser.add_argument("-L", "--logfile",
            help="Create log at the specified path (default: no log file)")
    parser.add_argument("-v", "--verbose", action="count", default=0,
            help="Set verbosity. Can appear multiple times to increase verbosity level.")
    parser.add_argument("-d", "--daemon", action="store_true", default=False,
            help="Start the app minimized to system tray.")
    parser.add_argument("-S", "--serial",
            help="Start the app in serial mode with the specified port.")
    parser.add_argument("-H", "--http",
            help="Start the app in HTTP mode with the specified address.")
    parser.add_argument("-R", "--reset", action="store_true", default=False,
            help="Reset the app settings.")
    parser.add_argument("--version", action="version", version="MiniMonitor Connector %s" % minimonitorconnector.__version__)

    args = parser.parse_args()
    
    if sys.stdout is None:
        args.verbose = 0
    
    if args.verbose > 0:
        logging.basicConfig(
                level=__verbosity_level(args.verbose),
                filename=args.logfile,
                format="%(asctime)s: [%(levelname)s] (%(name)s): %(message)s")
    else:
        logging.disable()

    if args.reset:
        logger.info("Resetting persistent storage.")
        settings.reset()

    win = minimonitor.MiniMonitor(hidden=args.daemon, port=args.serial, address=args.http)
    
    if not args.daemon:
        win.show()

    global app
    sys.exit(app.exec())

if __name__ == '__main__':
    main()
