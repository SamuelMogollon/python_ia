from gestionar_json import cargar, guardar, generar_id, obtener_por_id
from gestionar_usuario import listar_usuario, validar_usuario
from validaciones import validar_entero, validar_menu
from gestionar_herramienta import listar_herramienta, validar_herramienta
from transformaciones import solicitar_fecha_inicio, gestionar, rechazar
from datetime import timedelta

NOMBRE_ARCHIVO = 'prestamos.json'


def guardar_prestamo():
    registros = cargar(NOMBRE_ARCHIVO)
    diccionario = {}
    diccionario['id'] = generar_id(registros)
    listar_usuario()
    id_usuario = validar_entero('Ingrese el id del usuario: ')
    while (validar_usuario(id_usuario) == False):
        id_usuario = validar_entero('Error, usuario no encontrada. Intente nuevamente: ')
    diccionario['usuario'] = validar_usuario(id_usuario)
    listar_herramienta()
    id_herramienta = validar_entero('Ingrese el id de la herramienta: ')
    while (validar_herramienta(id_herramienta) == False):
        id_herramienta = validar_entero('Error, Herramienta no enctrada. Intente nuevamente: ')
    diccionario['herramienta'] = validar_herramienta(id_herramienta)
    diccionario['cantidad'] = validar_entero('Ingrese la cantidad de herramientas a solicitar: ')
    diccionario['fecha_inicio'] = solicitar_fecha_inicio()
    dias = validar_entero('Ingrese la cantidad de días a usar la herramienta: ')
    diccionario['fecha_final'] = diccionario.get('fecha_inicio', 'Clave no encontrada') + timedelta(days=dias)
    diccionario['fecha_inicio'] = str(diccionario.get('fecha_inicio', 'fecha inicio no encontrada'))
    diccionario['fecha_final'] = str(diccionario.get('fecha_final', 'fecha final no encontrada'))
    diccionario['estado'] = 'En proceso'
    diccionario['observaciones'] = 'Pendiente'
    registros.append(diccionario)
    guardar(NOMBRE_ARCHIVO, registros)
    print('DATOS GUARDADOS CORRECTAMENTE!')
    print(f"SU ID ES {diccionario.get('id', 'ID no encontrado')}, POR FAVOR GUARDELO PARA HACER SEGUIMIENTO")


def listar_prestamo():
    registros = cargar(NOMBRE_ARCHIVO)
    for elemento in registros:
        print(f'''\n            ****************************\n            ID:             {elemento.get('id','Clave no encontrada')}\n            Usuario:        {elemento.get('usuario','Clave no encontrada').get('nombre','clave no encontrada')}\n            ID Usuario:     {elemento.get('usuario', 'clave erronea').get('id','Clave no encontrada')}\n            Herramienta:    {elemento.get('herramienta','clave erronea').get('nombre','Clave no encontrada')}\n            ID Herramienta: {elemento.get('herramienta','Clave no encontrada').get('id','Clave no encontrada')}\n            Fecha Inicio:   {elemento.get('fecha_inicio','Clave no encontrada')}\n            Fecha Entrega:  {elemento.get('fecha_final','Clave no encontrada')}\n            Cantidad:       {elemento.get('cantidad','Clave no encontrada')}\n            Estado:         {elemento.get('estado','Clave no encontrada')}\n            Observaciones:  {elemento.get('observaciones','Clave no encontrada')}\n            ''')


def consultar_prestamo():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No hay registros en este momento')
        return
    id_usuario = validar_entero('Ingrese el id de su Usuario. Si no lo conoce contacte al administrador: ')
    for elemento in registros:
        if elemento.get('usuario', 'Clave no encontrada').get('id', 'id no encontrado') == id_usuario:
            print(f'''\n                    ****************************\n                    ID:             {elemento.get('id','Clave no encontrada')}\n                    Usuario:        {elemento.get('usuario','Clave no encontrada').get('nombre','clave no encontrada')}\n                    ID Usuario:     {elemento.get('usuario', 'clave erronea').get('id','Clave no encontrada')}\n                    Herramienta:    {elemento.get('herramienta','clave erronea').get('nombre','Clave no encontrada')}\n                    ID Herramienta: {elemento.get('herramienta','Clave no encontrada').get('id','Clave no encontrada')}\n                    Fecha Inicio:   {elemento.get('fecha_inicio','Clave no encontrada')}\n                    Fecha Entrega:  {elemento.get('fecha_final','Clave no encontrada')}\n                    Cantidad:       {elemento.get('cantidad','Clave cantidad no encontrada')}\n                    Estado:         {elemento.get('estado','Clave no encontrada')}\n                    Observaciones:  {elemento.get('observaciones','Clave no encontrada')}\n                    ''')


def buscar_prestamo():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede buscar porque no hay registros')
        return
    id_buscar = validar_entero("Ingrese el id a buscar: ")
    elemento = obtener_por_id(registros, id_buscar)
    if elemento:
        print(f'''\n                    ****************************\n                    ID:             {elemento.get('id','Clave no encontrada')}\n                    Usuario:        {elemento.get('usuario','Clave no encontrada').get('nombre','clave no encontrada')}\n                    ID Usuario:     {elemento.get('usuario', 'clave erronea').get('id','Clave no encontrada')}\n                    Herramienta:    {elemento.get('herramienta','clave erronea').get('nombre','Clave no encontrada')}\n                    ID Herramienta: {elemento.get('herramienta','Clave no encontrada').get('id','Clave no encontrada')}\n                    Fecha Inicio:   {elemento.get('fecha_inicio','Clave no encontrada')}\n                    Fecha Entrega:  {elemento.get('fecha_final','Clave no encontrada')}\n                    Estado:         {elemento.get('estado','Clave no encontrada')}\n                    Observaciones:  {elemento.get('observaciones','Clave no encontrada')}\n                    ''')
        return
    print('NO SE ENCONTRÓ EL ID: ', id_buscar)


def gestionar_prestamo():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede gestionar porque no hay registros')
        return
    listar_prestamo()
    id_prestamo = validar_entero('Ingrese el id del prestamo a gestionar: ')
    elemento = obtener_por_id(registros, id_prestamo)
    if not elemento:
        print('NO SE ENCONTRÓ EL ID: ', id_prestamo)
        return
    op_gestionar = validar_menu('\n                                            Seleccione que opción desea realizar con el prestamo:\n                                            1. Gestionar\n                                            2. Rechazar\n                                            ', 1, 2)
    if op_gestionar == 1:
        gestionar(elemento.get('herramienta', 'clave no encontrado').get('id', 'clave no encontrada'), elemento)
    elif op_gestionar == 2:
        rechazar(elemento)
    guardar(NOMBRE_ARCHIVO, registros)


def eliminar_prestamo():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede eliminar porque no hay registros')
        return
    listar_prestamo()
    id_buscar = validar_entero("Ingrese el id a eliminar: ")
    elemento = obtener_por_id(registros, id_buscar)
    if elemento:
        print(f"{elemento.get('nombre','clave no encontrada')} ya no esta entre nosotros!")
        registros.remove(elemento)
        guardar(NOMBRE_ARCHIVO, registros)
        return
    print('NO SE ENCONTRÓ EL ID: ', id_buscar)