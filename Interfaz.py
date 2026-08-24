import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QFrame, QLabel, QPushButton
from PyQt6.QtGui import QAction, QFont
from PyQt6.QtCore import Qt

ESTILO_OSCURO = """
    QWidget {
        background-color: #121214;
        color: #EDEDED;
        font-family: 'Segoe UI', sans-serif;
    }
    QMenuBar {
        background-color: #1A1A1E;
        color: #EDEDED;
    }
    QMenuBar::item:selected {
        background-color: #6C5CE7;
    }
    QMenu {
        background-color: #1A1A1E;
        color: #EDEDED;
        border: 1px solid #2D2D35;
    }
    QMenu::item:selected {
        background-color: #6C5CE7;
    }
"""

class AplicacionPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestión de Configuración de Usuario")
        self.setGeometry(100, 100, 700, 450)
        self.setStyleSheet(ESTILO_OSCURO)

        self.crear_menu()

    def crear_menu(self):
        barra_menu = self.menuBar()

        menu_archivo = barra_menu.addMenu("Archivo")
        menu_archivo.addAction("Nuevo\tCtrl+N")
        menu_archivo.addAction("Abrir\tCtrl+O")
        menu_archivo.addAction("Guardar\tCtrl+S")
        menu_archivo.addSeparator()
        menu_archivo.addAction("Salir")

        barra_menu.addMenu("Edición")
        barra_menu.addMenu("Ver")

        accion_settings = QAction("Settings", self)
        barra_menu.addAction(accion_settings)

        barra_menu.addMenu("Ayuda")


app = QApplication(sys.argv)
ventana = AplicacionPrincipal()
ventana.show()
sys.exit(app.exec())