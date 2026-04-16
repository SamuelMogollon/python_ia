from validaciones import validar_menu
from gestionar_prestamo import *

def menu_prestamo():
    while True:
        op_herramienta=validar_menu('''
                        1. Registrar prestamo
                        2. Gestionar prestamo
                        3. Consultar tus prestamos
                        4. Buscar una solicitud de prestamo
                        5. Ver solicitudes prestamo
                        6. Eliminar solicitudes
                        7. Salir
                        ''',1,7)
        if op_herramienta == 1:
            guardar_prestamo()
        elif op_herramienta == 2:
            gestionar_prestamo()
        elif op_herramienta == 3:
            consultar_prestamo()
        elif op_herramienta == 4:
            buscar_prestamo()
        elif op_herramienta == 5:
            listar_prestamo()
        elif op_herramienta == 6:
            eliminar_prestamo()
        elif op_herramienta == 7:
            break
