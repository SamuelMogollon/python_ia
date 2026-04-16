from validaciones import validar_entero, validar_texto
from datetime import datetime, date, timedelta
from gestionar_json import cargar, guardar
from logs import historial


def transformar_estado(estado: int) -> str:
    return {1: 'Activo', 2: 'En reparación'}.get(estado, 'Inactiva')


def transformar_tipo(tipo: int) -> str:
    return 'Residente' if tipo == 1 else 'Administrador'


def solicitar_fecha_inicio() -> date:
    while True:
        try:
            anio = validar_entero('Ingrese el año de la solicitud: ')
            mes = validar_entero('Ingrese el mes de la solicitud: ')
            dia = validar_entero('Ingrese el dia de la solicitud: ')
            fecha_guardada = date(anio, mes, dia)
            return fecha_guardada
        except Exception as e:
            print(f'Fecha inválida: {e}. Intente nuevamente.')


def gestionar(id: int, elemento: dict) -> None:
    registros = cargar('herramientas.json')
    for elemento_herramienta in registros:
        if elemento_herramienta.get('id') == id:
            cantidad_prestamo = int(elemento.get('cantidad', 0))
            cantidad_herramienta = int(elemento_herramienta.get('cantidad', 0))
            if cantidad_herramienta >= cantidad_prestamo:
                elemento_herramienta['cantidad'] = cantidad_herramienta - cantidad_prestamo
                elemento['estado'] = 'Aceptada'
                elemento['observaciones'] = 'Se aprueba la solicitud, NO olivdes devolver la herramienta en su fecha destinada'
                restante = elemento_herramienta.get('cantidad', 0)
                print(f'Se acepta la solicitud debido a que hay stock de la herramienta, y queda un total de {restante} unidades de esa herramienta en Stock')
                guardar('herramientas.json', registros)
            else:
                elemento['estado'] = 'Rechazada'
                elemento['observaciones'] = 'Se rechaza por no haber stock disponible'
                print('No se puede gestionar esta solicitud debido a que no hay suficiente Stock')
                historial('Se solicito un prestamo de herramienta pero fue rechazado por no haber suficiente stock solicitado')


def rechazar(elemento: dict) -> None:
    elemento['observaciones'] = validar_texto('Ingrese el motivo por el cual rechaza la solicitud de prestamo: ', 1, 100)
    elemento['estado'] = 'Rechazada'

    






