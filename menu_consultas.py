from validaciones import validar_menu
from gestionar_consultas import *

def menu_reportes():
    while True:
        op_herramienta=validar_menu('''
                        __________________________________________
                        /                                          \\
                        |       REPORTE Y CONSULTAS GENERALES      |
                        |__________________________________________/
                        
                        Filtros de información disponibles:
                        
                            [1]  Stock mínimo (Baja disponibilidad)
                            [2]  Solicitudes en proceso / completadas
                            [3]  Buscar solicitudes por usuario
                            [4]  Herramientas más usadas
                            [5]  Usuarios con más prestamos
                            [6]  Volver al menú anterior
                            
                        __________________________________________
                        >>> Selecciona el reporte a generar (1-4):''',1,6)
        if op_herramienta == 1:
            stock_minimo()
        elif op_herramienta == 2:
            activos_completados()
        elif op_herramienta == 3:
            historial_usuarios()
        elif op_herramienta == 4:
            herramienta_mas_usada()
        elif op_herramienta == 5:
            usuario_mas_usado()
        elif op_herramienta == 6:
            break