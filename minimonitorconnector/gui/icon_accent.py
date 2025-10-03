
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtGui import QPainter, QPalette, QPixmap, QColor
from PySide6.QtWidgets import QApplication

class IconAccent(QIcon):
    
    def __init__(self, icon_path):

        pixmap = QPixmap(icon_path)

        if "Accent" in (c.name for c in QPalette.ColorRole):
            with QPainter(pixmap) as painter:
                painter.setCompositionMode(QPainter.CompositionMode_SourceIn)
                app = QApplication.instance()
                color = app.palette().color(QPalette.ColorRole.Accent)
                painter.setBrush(color)
                painter.setPen(color)
                painter.drawRect(pixmap.rect())

        super().__init__(pixmap)
