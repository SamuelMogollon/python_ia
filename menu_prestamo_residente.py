from validaciones import validar_menu
from gestionar_prestamo import *

def menu_prestamo_residente():
    while True:
        op_herramienta=validar_menu('''
                        __________________________________________
                        /                                          \\
                        |       ÁREA RESIDENTE: MIS PRÉSTAMOS      |
                        |__________________________________________/
                        
                        ¿En qué podemos ayudarte hoy?
                        
                            [1]  Solicitar un nuevo préstamo
                            [2]  Consultar el estado de mis préstamos
                            [3]  Volver al menú anterior
                            
                        __________________________________________
                        >>> Selecciona una opción (1-3):''',1,3)
        if op_herramienta == 1:
            guardar_prestamo()
        elif op_herramienta == 2:
            consultar_prestamo()
        elif op_herramienta == 3:
            break
