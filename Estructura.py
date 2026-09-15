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
            return CONFIG_PREDETERMINADA.copy(), "Archivo no encontrado"

        try:
            with open(ARCHIVO_CONFIG, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)

                # Checamos que vengan todos los campos por si alguien borró una clave a mano >:(
                if not isinstance(datos, dict):
                    raise ValueError("El contenido del archivo no es un objeto válido.")

                # Validar que tamano_fuente
                if "tamano_fuente" in datos:

                    if not isinstance(datos["tamano_fuente"], int):
                        raise ValueError(
                            "El tamaño de fuente debe ser un número entero."
                        )

                    if datos["tamano_fuente"] < 8 or datos["tamano_fuente"] > 40:
                        raise ValueError(
                            "El tamaño de fuente debe estar entre 8 y 40."
                        )

                # Rellenar cualquier clave faltante
                config_completa = CONFIG_PREDETERMINADA.copy()
                config_completa.update(datos)
                return (config_completa,
                    "Configuración cargada correctamente.",
                )

        #Archivo corrupto / formato inválido
        except (json.JSONDecodeError, ValueError) as error:
            print(f"ADVERTENCIA: Archivo corrupto ({error}). Usando defaults.")
            return (CONFIG_PREDETERMINADA.copy(),f"Archivo corrupto: {str(error)}",
            )

        #Sin permisos de lectura
        except PermissionError:
            print("ADVERTENCIA: Sin permisos para leer el archivo.")
            return (CONFIG_PREDETERMINADA.copy(),"Error: Sin permisos de lectura.",
            )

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
            try:
                if os.path.exists(ARCHIVO_TEMPORAL):
                    os.remove(ARCHIVO_TEMPORAL)
            except OSError:
                pass