import sys
from pathlib import Path
from PySide6.QtCore import Qt

# Garante que /src esteja no PYTHONPATH
BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow

def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Price Tool")
    

    window = MainWindow()

    # Define tamanho fixo
    window.setFixedSize(800, 550)

    # Centraliza a janela na tela
    screen = app.primaryScreen()
    center_point = screen.availableGeometry().center()
    frame = window.frameGeometry()
    frame.moveCenter(center_point)
    window.move(frame.topLeft())

    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
