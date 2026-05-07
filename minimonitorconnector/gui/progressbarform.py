"""
@file progressbarform.py

@brief Complete Qt designer generated class for the progressbar form

Copyright 2026 Francesco Aiello
SPDX-License-Identifier: Apache-2.0
"""

from PySide6.QtCore import QThreadPool, QRunnable, Signal, QObject
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QDialog

from minimonitorconnector.gui import __progressbarform_base as progressbarform_base
from minimonitorconnector.res import icons

import logging
logger = logging.getLogger(__name__)

class WorkerSignals(QObject):
    progress = Signal(int)
    finished = Signal()
    error = Signal(str)

class Worker(QRunnable):
    def __init__(self, work_fn):
        super().__init__()
        self.work_fn = work_fn
        self.signals = WorkerSignals()

    def run(self):
        try:
            ret = self.work_fn(lambda x : self.signals.progress.emit(int(x)))
            self.signals.finished.emit()
        except Exception as e:
            self.signals.error.emit(str(e))

class ProgressBarForm(QDialog, progressbarform_base.Ui_ProgressBarForm):

    def __init__(self, fn, title = "Progress", subtitle="Progress"):
        super().__init__()
        self.setupUi(title=title, subtitle=subtitle)
        self.error = False

        self.worker = Worker(fn)
        self.worker.signals.progress.connect(self.bar.setValue)
        self.worker.signals.finished.connect(self.completed)
        self.worker.signals.error.connect(self.handle_error)

        QThreadPool.globalInstance().start(self.worker)

    def setupUi(self, title, subtitle):
        super().setupUi(self)

        icon = QIcon(icons.ICON_APP)
        self.setWindowIcon(icon)

        self.setWindowTitle(title)
        self.subtitle_lbl.setText(subtitle)

        self.continue_btn.clicked.connect(self.continue_btn_clicked)

        self.continue_btn.setEnabled(False)

    ### button actions ###

    def completed(self):
        self.bar.setValue(100)
        self.continue_btn.setEnabled(True)
        self.subtitle_lbl.setText("Completed.")

    def continue_btn_clicked(self):
        logger.debug("continue button pressed")
        if self.error:
            self.reject()
        else:
            self.accept()

    def handle_error(self, message):
        logger.error("Worker failed: %s" % message)
        self.bar.setValue(0)
        self.continue_btn.setEnabled(True)
        self.subtitle_lbl.setText("Failed.")
        self.error = True



















