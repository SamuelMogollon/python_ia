import os
from typing import Optional


def cargar_txt(nombre_archivo: str) -> str:
    try:
        if os.path.exists(nombre_archivo):
            with open(nombre_archivo, "r", encoding="utf-8") as archivo:
                return archivo.read()
        return ""
    except Exception as e:
        print(f'Error al leer {nombre_archivo}: {e}')
        return ""


def guardar_txt(nombre_archivo: str, mensaje: str) -> None:
    os.makedirs(os.path.dirname(nombre_archivo) or '.', exist_ok=True)
    with open(nombre_archivo, "a", encoding="utf-8") as archivo:
        archivo.write(mensaje + "\n")
