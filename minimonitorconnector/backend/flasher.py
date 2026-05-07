
import esptool
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO

from re import search
import logging
logger = logging.getLogger(__name__)

class BufferWithBar(StringIO):

    def __init__(self, progress_cb, *a, **b):
        super().__init__(*a, **b)
        self.progress_cb = progress_cb

    def write(self, s, *a, **b):
        # Writing at 0x0017d000 [============================> ]  99.8% 1560576/1564096 bytes... 
        match = search("(([0-9]+)(.[0-9]+)?)%", s)
        # group[0] = 99.8%
        # group[1] = 99.8
        # group[2] = 99
        # group[3] = .8

        if match and self.progress_cb:
            try:
                self.progress_cb(int(match.group(2)))
            except Exception as e:
                logger.error("Error updating progress bar: %s" % str(e))

        super().write(s, *a, **b)
    

def flash(filename, port, progress_cb = None):
    buffer = BufferWithBar(progress_cb=progress_cb)
    with esptool.detect_chip(port) as esp:
        esptool.attach_flash(esp)
        with redirect_stdout(buffer), redirect_stderr(buffer):
            esptool.write_flash(esp, [(0, filename)])
    return buffer.getvalue()


def image_info(filename):
    buffer = StringIO()
    with redirect_stdout(buffer):
        esptool.image_info(filename)
    return buffer.getvalue()