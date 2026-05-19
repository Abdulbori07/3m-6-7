import sys

from PyQt6.QtWidgets import QApplication

from database import engine
from models import Base
from ui import LibraryWindow


Base.metadata.create_all(bind=engine)

app = QApplication(sys.argv)

window = LibraryWindow()
window.show()

sys.exit(app.exec())