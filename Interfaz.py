import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QFrame, QLabel, QPushButton
from PyQt6.QtGui import QAction, QFont
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QDialog, QLineEdit, QComboBox, QSpinBox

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

    def crear_cuerpo(self):
        widget_central = QWidget()
        layout_central = QHBoxLayout(widget_central)

        # Panel lateral izquierdo
        panel_izq = QFrame()
        panel_izq.setStyleSheet("background-color: #1A1A1E; border-radius: 8px;")
        layout_izq = QVBoxLayout(panel_izq)

        lbl_avatar = QLabel("👤")
        lbl_avatar.setFont(QFont("Segoe UI", 40))
        lbl_avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)

        lbl_bienvenida = QLabel("¡Bienvenido!")
        lbl_bienvenida.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        lbl_bienvenida.setStyleSheet("color: #6C5CE7;")
        lbl_bienvenida.setAlignment(Qt.AlignmentFlag.AlignCenter)

        lbl_sub = QLabel("Gestiona tu configuración\ndesde Settings.")
        lbl_sub.setStyleSheet("color: #888;")
        lbl_sub.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout_izq.addStretch()
        layout_izq.addWidget(lbl_avatar)
        layout_izq.addWidget(lbl_bienvenida)
        layout_izq.addWidget(lbl_sub)
        layout_izq.addStretch()

        # Panel central derecho
        layout_der = QVBoxLayout()
        layout_der.setAlignment(Qt.AlignmentFlag.AlignCenter)

        lbl_banner = QLabel("⚙")
        lbl_banner.setFont(QFont("Segoe UI", 60))
        lbl_banner.setAlignment(Qt.AlignmentFlag.AlignCenter)

        lbl_titulo_main = QLabel("Gestión de Configuración de Usuario")
        lbl_titulo_main.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))

        lbl_desc = QLabel("Personaliza tu experiencia y guarda tu configuración de forma segura.")
        lbl_desc.setStyleSheet("color: #888;")

        btn_open_settings = QPushButton("⚙  Abrir Settings")
        btn_open_settings.setStyleSheet(
            "background-color: #6C5CE7; color: white; font-weight: bold; padding: 10px 20px;")
        btn_open_settings.clicked.connect(self.abrir_settings)

        layout_der.addWidget(lbl_banner)
        layout_der.addWidget(lbl_titulo_main)
        layout_der.addWidget(lbl_desc)
        layout_der.addSpacing(15)
        layout_der.addWidget(btn_open_settings)

        layout_central.addWidget(panel_izq, 1)
        layout_central.addLayout(layout_der, 2)

        self.setCentralWidget(widget_central)

    def abrir_settings(self):
        pass

app = QApplication(sys.argv)
ventana = AplicacionPrincipal()
ventana.show()
sys.exit(app.exec())