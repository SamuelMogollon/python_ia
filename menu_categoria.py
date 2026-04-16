from validaciones import validar_menu
from gestionar_categoria import *
from logs import historial
def menu_categoria():
    while(True):
        op=validar_menu('''
            __________________________________________
            /                                          \\
            |        CONFIGURACIÓN: CATEGORÍAS         |
            |__________________________________________/
            
            Organización de Herramientas del Barrio:
            
                [1] Registrar nueva categoría
                [2] Actualizar datos existentes
                [3] Listar todas las categorías
                [4] Buscar categoría específica
                [5] Eliminar categoría
                [6] Volver al menú anterior
            __________________________________________
            >>> Selecciona una opción (1-6):''', 1,6)
        if op == 1:
            guardar_categoria()
            historial('Se ha creado una nueva categoria ')
        elif op == 2:
            actualizar_categoria()
            historial('Se ha actualizado una categoria ')
        elif op == 3:
            listar_categoria()
        elif op == 4:
            buscar_categoria()
        elif op == 5:
            eliminar_categoria()
            historial('Se ha eliminado una categoria ')
        elif op == 6:
            break