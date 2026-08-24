import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QFrame, QLabel, QPushButton
from PyQt6.QtWidgets import QDialog, QLineEdit, QComboBox, QSpinBox
from PyQt6.QtWidgets import QColorDialog, QFileDialog, QMessageBox
from PyQt6.QtGui import QAction, QFont
from PyQt6.QtCore import Qt

# Estilo global oscuro/morado (QSS)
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
    QLineEdit, QComboBox, QSpinBox {
        background-color: #1A1A1E;
        border: 1px solid #2D2D35;
        border-radius: 6px;
        padding: 6px;
        color: #EDEDED;
    }
    QPushButton {
        background-color: #2D2D35;
        border-radius: 6px;
        padding: 8px 14px;
        color: #EDEDED;
    }
    QPushButton:hover {
        background-color: #3D3D48;
    }
"""


# 1. Aplicación Principal primero (tu orden)
class AplicacionPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestión de Configuración de Usuario")
        self.setGeometry(100, 100, 700, 450)
        self.setStyleSheet(ESTILO_OSCURO)

        self.crear_menu()
        self.crear_cuerpo()

    def crear_menu(self):
        barra_menu = self.menuBar()

        # Menús requeridos (Simulados)
        menu_archivo = barra_menu.addMenu("Archivo")
        menu_archivo.addAction("Nuevo\tCtrl+N")
        menu_archivo.addAction("Abrir\tCtrl+O")
        menu_archivo.addAction("Guardar\tCtrl+S")
        menu_archivo.addSeparator()
        menu_archivo.addAction("Salir")

        barra_menu.addMenu("Edición")
        barra_menu.addMenu("Ver")

        # Opción Settings Funcional
        accion_settings = QAction("Settings", self)
        accion_settings.triggered.connect(self.abrir_settings)
        barra_menu.addAction(accion_settings)

        barra_menu.addMenu("Ayuda")

    def crear_cuerpo(self):
        widget_central = QWidget()
        layout_central = QHBoxLayout(widget_central)

        # Lateral con bienvenida
        panel_izq = QFrame()
        panel_izq.setStyleSheet("background-color: #1A1A1E; border-radius: 8px;")
        layout_izq = QVBoxLayout(panel_izq)

        lbl_bienvenida = QLabel("¡Bienvenido!")
        lbl_bienvenida.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        lbl_bienvenida.setStyleSheet("color: #6C5CE7;")
        lbl_bienvenida.setAlignment(Qt.AlignmentFlag.AlignCenter)

        lbl_sub = QLabel("Gestiona tu configuración\ndesde Settings.")
        lbl_sub.setStyleSheet("color: #888;")
        lbl_sub.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout_izq.addStretch()
        layout_izq.addWidget(lbl_bienvenida)
        layout_izq.addWidget(lbl_sub)
        layout_izq.addStretch()

        # Panel derecho con bienvenida visual
        layout_der = QVBoxLayout()
        layout_der.setAlignment(Qt.AlignmentFlag.AlignCenter)

        lbl_titulo_main = QLabel("Gestión de Configuración de Usuario")
        lbl_titulo_main.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))

        lbl_desc = QLabel("Personaliza tu experiencia y guarda tu configuración de forma segura.")
        lbl_desc.setStyleSheet("color: #888;")

        btn_open_settings = QPushButton("Abrir Settings")
        btn_open_settings.setStyleSheet(
            "background-color: #6C5CE7; color: white; font-weight: bold; padding: 10px 20px;")
        btn_open_settings.clicked.connect(self.abrir_settings)

        layout_der.addWidget(lbl_titulo_main)
        layout_der.addWidget(lbl_desc)
        layout_der.addSpacing(15)
        layout_der.addWidget(btn_open_settings)

        layout_central.addWidget(panel_izq, 1)
        layout_central.addLayout(layout_der, 2)

        self.setCentralWidget(widget_central)

    def abrir_settings(self):
        ventana = VentanaSettings(self)
        ventana.exec()


# 2. Ventana Settings después (sin sangría a la izquierda)
class VentanaSettings(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Settings")
        self.setFixedSize(650, 420)
        self.setStyleSheet(ESTILO_OSCURO)

        self.color_menu_hex = "#2B2D31"
        self.color_letra_hex = "#EDEDED"
        self.ruta_foto = ""

        self.init_ui()

    def init_ui(self):
        layout_principal = QHBoxLayout(self)

        # 1. Panel Lateral Izquierdo
        panel_lateral = QFrame()
        panel_lateral.setStyleSheet("background-color: #1A1A1E; border-radius: 8px;")
        layout_lateral = QVBoxLayout(panel_lateral)

        btn_general = QPushButton("General")
        btn_general.setStyleSheet("background-color: #6C5CE7; color: white; text-align: left; font-weight: bold;")

        layout_lateral.addWidget(btn_general)
        layout_lateral.addWidget(QPushButton("Apariencia"))
        layout_lateral.addWidget(QPushButton("Colores"))
        layout_lateral.addWidget(QPushButton("Cuenta"))
        layout_lateral.addWidget(QPushButton("Avanzado"))
        layout_lateral.addStretch()

        # 2. Formulario Principal (Derecha)
        layout_form = QVBoxLayout()

        lbl_titulo = QLabel("Configuración General")
        lbl_titulo.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        layout_form.addWidget(lbl_titulo)

        # Campos
        layout_form.addWidget(QLabel("Nombre de usuario:"))
        self.txt_usuario = QLineEdit("María González")
        layout_form.addWidget(self.txt_usuario)

        layout_form.addWidget(QLabel("Tema de interfaz:"))
        self.cmb_tema = QComboBox()
        self.cmb_tema.addItems(["Oscuro", "Claro"])
        layout_form.addWidget(self.cmb_tema)

        layout_form.addWidget(QLabel("Idioma:"))
        self.cmb_idioma = QComboBox()
        self.cmb_idioma.addItems(["es / es-ES (Español)", "en / en-US (English)"])
        layout_form.addWidget(self.cmb_idioma)

        layout_form.addWidget(QLabel("Tamaño de fuente:"))
        self.spn_fuente = QSpinBox()
        self.spn_fuente.setValue(14)
        layout_form.addWidget(self.spn_fuente)

        # Selector Color Menú
        row_color_menu = QHBoxLayout()
        row_color_menu.addWidget(QLabel("Color de la barra de menú:"))
        self.btn_sample_menu = QPushButton(self.color_menu_hex)
        self.btn_sample_menu.setStyleSheet(f"background-color: {self.color_menu_hex}; border: 1px solid #555;")
        self.btn_sample_menu.clicked.connect(self.seleccionar_color_menu)
        row_color_menu.addWidget(self.btn_sample_menu)
        layout_form.addLayout(row_color_menu)

        # Selector Color Letra
        row_color_letra = QHBoxLayout()
        row_color_letra.addWidget(QLabel("Color de letra:"))
        self.btn_sample_letra = QPushButton(self.color_letra_hex)
        self.btn_sample_letra.setStyleSheet(
            f"background-color: {self.color_letra_hex}; color: #000; border: 1px solid #555;")
        self.btn_sample_letra.clicked.connect(self.seleccionar_color_letra)
        row_color_letra.addWidget(self.btn_sample_letra)
        layout_form.addLayout(row_color_letra)

        # Foto de perfil
        row_foto = QHBoxLayout()
        btn_foto = QPushButton("Cambiar foto...")
        btn_foto.clicked.connect(self.seleccionar_foto)
        self.lbl_ruta_foto = QLabel("Sin foto seleccionada")
        self.lbl_ruta_foto.setStyleSheet("color: #888; font-size: 10pt;")
        row_foto.addWidget(btn_foto)
        row_foto.addWidget(self.lbl_ruta_foto)
        layout_form.addLayout(row_foto)

        # Botones inferiores
        layout_botones = QHBoxLayout()
        layout_botones.addStretch()

        btn_cancelar = QPushButton("Cancelar")
        btn_cancelar.clicked.connect(self.reject)

        btn_guardar = QPushButton("Guardar cambios")
        btn_guardar.setStyleSheet("background-color: #6C5CE7; color: white; font-weight: bold;")
        btn_guardar.clicked.connect(self.guardar_simulado)

        layout_botones.addWidget(btn_cancelar)
        layout_botones.addWidget(btn_guardar)

        layout_form.addLayout(layout_botones)

        # Integración al Layout Principal
        layout_principal.addWidget(panel_lateral, 1)
        layout_principal.addLayout(layout_form, 2)

    def seleccionar_color_menu(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.color_menu_hex = color.name()
            self.btn_sample_menu.setText(self.color_menu_hex)
            self.btn_sample_menu.setStyleSheet(f"background-color: {self.color_menu_hex};")

    def seleccionar_color_letra(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.color_letra_hex = color.name()
            self.btn_sample_letra.setText(self.color_letra_hex)
            self.btn_sample_letra.setStyleSheet(f"background-color: {self.color_letra_hex}; color: #000;")

    def seleccionar_foto(self):
        ruta, _ = QFileDialog.getOpenFileName(self, "Seleccionar imagen", "", "Archivos de imagen (*.png *.jpg *.jpeg)")
        if ruta:
            self.ruta_foto = ruta
            self.lbl_ruta_foto.setText(ruta.split("/")[-1])

    def guardar_simulado(self):
        QMessageBox.information(self, "Éxito", "Configuración guardada correctamente.")
        self.accept()

app = QApplication(sys.argv)
ventana = AplicacionPrincipal()
ventana.show()
sys.exit(app.exec())