from validaciones import validar_menu
from gestionar_herramienta import *
from logs import historial

def menu_herramienta():
    while True:
        op_herramienta=validar_menu('''
                        __________________________________________
                        /                                          \\
                        |    🛠️  INVENTARIO: GESTIÓN DE HERRAMIENTAS  |
                        |__________________________________________/
                        
                        Panel de Control - Selecciona una acción:
                        
                            [1] Registrar nueva herramienta
                            [2] Actualizar datos existentes
                            [3] Listar inventario completo
                            [4] Buscar herramienta especifíca
                            [5] Eliminar del sistema
                            [6] Volver al menú anterior
                            
                        __________________________________________
                        >>> Digita tu opción (1-6): ''',1,6)
        if op_herramienta == 1:
            guardar_herramienta()
            historial('Se ha registrado una herramienta nueva ')
        elif op_herramienta == 2:
            actualizar_herramienta()
            historial('Se ha actualizado una herramienta ')
        elif op_herramienta == 3:
            listar_herramienta()
        elif op_herramienta == 4:
            buscar_herramienta()
        elif op_herramienta == 5:
            eliminar_herramienta()
            historial('Se ha eliminado una herramienta ')
        elif op_herramienta == 6:
            break