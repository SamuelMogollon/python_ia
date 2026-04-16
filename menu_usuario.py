from validaciones import validar_menu
from gestionar_usuario import *
from logs import historial
def menu_usuario():
    while True:
        op_herramienta=validar_menu('''
                    __________________________________________
                    /                                          \\
                    |       DIRECTORIO: GESTIÓN DE USUARIOS     |
                    |__________________________________________/
                    
                    Administración de Miembros del Vecindario:
                    
                        [1]  Registrar nuevo usuario
                        [2]  Actualizar datos existentes
                        [3]  Listar todos los residentes
                        [4]  Buscar usuario especifíco
                        [5]  Eliminar del sistema
                        [6]  Volver al menú anterior
                        
                    __________________________________________
                    >>> Selecciona una gestión (1-6):''',1,6)
        if op_herramienta == 1:
            guardar_usuario()
            historial('Se ha creado un nuevo usuario ')
        elif op_herramienta == 2:
            actualizar_usuario()
            historial('Se ha actualizado un usuario ')
        elif op_herramienta == 3:
            listar_usuario()
        elif op_herramienta == 4:
            buscar_usuario()
        elif op_herramienta == 5:
            eliminar_usuario()
            historial('Se ha eliminado un usuario ')
        elif op_herramienta == 6:
            break