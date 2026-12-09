import json

def cargar_datos(ruta):
    """
    Carga información desde un archivo JSON.

    Returns:
        list: Lista de diccionarios.
    """
    archivo = open(ruta, "r", encoding="utf-8")
    datos = json.load(archivo)
    archivo.close()

    return datos

def guardar_datos(ruta, datos):
    """
    Guarda la lista de datos en un archivo JSON.
    """
    archivo = open(ruta, "w", encoding="utf-8")
    json.dump(datos, archivo, indent=4, ensure_ascii=False)
    archivo.close()

