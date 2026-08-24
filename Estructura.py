ARCHIVO_CONFIG = "config.json"
ARCHIVO_RESPALDO = "config.bak"
ARCHIVO_TEMPORAL = "config.tmp"

# por si el archivo no existe o falla :(
CONFIG_PREDETERMINADA = {
    "nombre_usuario": "Usuario_Predeterminado",
    "tema": "claro",
    "idioma": "es-ES",
    "tamano_fuente": 12,
    "color_menu": "#FFFFFF",
    "color_letra": "#000000",
    "foto_perfil": ""
}

class ManejadorArchivo:
    @staticmethod
    def cargar_configuracion():
        pass

    @staticmethod
    def guardar_configuracion(datos):
        pass


