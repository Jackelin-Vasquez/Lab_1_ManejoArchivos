import os
import json
import shutil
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
        if not os.path.exists(ARCHIVO_CONFIG): #Revisaos si existe el archvio en la carp
            print("Archivo no encontrado. Se cargara la información predertminada.")
            return CONFIG_PREDETERMINADA.copy()

        try:
            with open(ARCHIVO_CONFIG, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)

                # Checamos que vengan todos los campos por si alguien borró una clave a mano >:(
                for clave in CONFIG_PREDETERMINADA:
                    if clave not in datos:
                        raise ValueError(f"Falta el campo {clave} en el archivo.")
                return datos
        except (json.JSONDecodeError, ValueError, PermissionError) as error:
            print(f"ADVERTENCIA: El archivo está corrupto ({error}). Usando defaults.")
            return CONFIG_PREDETERMINADA.copy()

    @staticmethod
    def guardar_configuracion(datos):
        exito = False
        mensaje = ""
        try:
            # Hacemos un backup si fuese necesario
            if os.path.exists(ARCHIVO_CONFIG):
                shutil.copy2(ARCHIVO_CONFIG, ARCHIVO_RESPALDO)

            # Escribimos en el archivo temporal primero
            with open(ARCHIVO_TEMPORAL, "w", encoding="utf-8") as archivo_temp:
                json.dump(datos, archivo_temp, ensure_ascii=False, indent=4)

            # Reemplazamos el archivo original
            os.replace(ARCHIVO_TEMPORAL, ARCHIVO_CONFIG)

            exito = True
            mensaje = "¡Configuración guardada con éxito!"

        except PermissionError:
            exito = False
            mensaje = "Error: No hay permisos de escritura en esta carpeta."

        except Exception as error:
            exito = False
            mensaje = f"Ocurrió un error al guardar: {str(error)}"

        finally:
            # Si ocurrió un error antes del reemplazo,
            # eliminamos el archivo temporal restante.
            if os.path.exists(ARCHIVO_TEMPORAL):
                os.remove(ARCHIVO_TEMPORAL)

        # Retorno único al final del método
        return exito, mensaje mira esta bien esto?