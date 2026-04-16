import os
import json
from typing import List, Any, Optional


def cargar(nombre_archivo: str) -> List[Any]:
    """Carga y devuelve la lista desde un archivo JSON.

    Devuelve una lista vacía si el archivo no existe o está vacío/corrupto.
    """
    try:
        if os.path.exists(nombre_archivo):
            with open(nombre_archivo, "r", encoding="utf-8") as archivo:
                contenido = json.load(archivo)
                return contenido or []
        return []
    except (json.JSONDecodeError, IOError) as ex:
        print(f'Error al cargar {nombre_archivo}: {ex}')
        return []


def guardar(nombre_archivo: str, lista_datos: List[Any]) -> None:
    """Guarda la lista en formato JSON (utf-8)."""
    with open(nombre_archivo, "w", encoding="utf-8") as archivo:
        json.dump(lista_datos, archivo, indent=4, ensure_ascii=False)


def generar_id(datos: List[dict]) -> int:
    """Genera un id incremental seguro a partir del máximo id presente."""
    try:
        max_id = max((int(item.get("id", 0)) for item in datos), default=0)
        return max_id + 1
    except Exception:
        return 1


def obtener_por_id(datos: List[dict], id_buscar: int) -> Optional[dict]:
    """Devuelve el elemento con id==id_buscar o None si no existe."""
    return next((d for d in datos if d.get("id") == id_buscar), None)