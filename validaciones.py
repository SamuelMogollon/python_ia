def validar_entero(mensaje):
    while True:
        try:
            dato = int(input(mensaje))
            while dato <= 0:
                dato = int(input('Error. Ingrese un numero positivo: '))
            return dato
        except ValueError:
            print('Error, solo se admiten número entero.')

def validar_decimales(mensaje):
    while True:
        try:
            dato = float(input(mensaje))
            while dato <= 0:
                dato = float(input('Error. Ingrese un numero positivo real: '))
            return dato
        except ValueError:
            print('Error, solo se admiten números decimales.')

def validar_texto(mensaje, cantidad_minima, cantidad_maxima):
    while True:
        dato = input(mensaje)
        if dato is None:
            print('Error, solo se admite texto')
            continue
        dato = dato.strip()
        caracteres = len(dato)
        if cantidad_minima <= caracteres <= cantidad_maxima:
            return dato
        print(f'Error, el texto debe tener entre {cantidad_minima} y {cantidad_maxima} caracteres.')

def validar_menu(mensaje, minimo, maximo):
    op = validar_entero(mensaje)
    while op < minimo or op > maximo:
        op = validar_entero('Error intentelo nuevamente: ')
    return op