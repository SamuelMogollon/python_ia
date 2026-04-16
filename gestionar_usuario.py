from gestionar_json import cargar, guardar, generar_id, obtener_por_id
from validaciones import validar_entero, validar_texto, validar_menu
from transformaciones import transformar_tipo
from gestionar_herramienta import listar_herramienta


NOMBRE_ARCHIVO = 'usuarios.json'


def guardar_usuario():
    registros = cargar(NOMBRE_ARCHIVO)
    diccionario = {
        'id': generar_id(registros),
        'nombre': validar_texto('Ingrese el nombre de la persona: ', 1, 30),
        'apellido': validar_texto('Ingrese el apellido de la persona: ', 1, 30),
        'telefono': validar_entero('Ingrese su numero de telefono: '),
        'direccion': validar_texto('Ingrese la dirección de residencia del usuario: ', 1, 50)
    }
    tipo_id = validar_menu('\n                                            Seleccion el tipo de usuario:\n                                            1. Residente\n                                            2. Administrador\n                                            ', 1, 2)
    diccionario['tipo'] = transformar_tipo(tipo_id)
    registros.append(diccionario)
    guardar(NOMBRE_ARCHIVO, registros)
    print('DATOS GUARDADOS CORRECTAMENTE!')


def listar_usuario():
    registros = cargar(NOMBRE_ARCHIVO)
    for elemento in registros:
        print(f'''\n            ****************************\n            ID:             {elemento.get('id','Clave no encontrada')}\n            Nombre:         {elemento.get('nombre','Clave no encontrada')}\n            Apellido:       {elemento.get('apellido', 'clave erronea')}\n            Telefono:       {elemento.get('telefono','clave erronea')}\n            Direccion:      {elemento.get('direccion','Clave no encontrada')}\n            Tipo Usuario:   {elemento.get('tipo','Clave no encontrada')}\n            ''')


def buscar_usuario():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede actualizar porque no hay registros')
        return
    id_buscar = validar_entero("Ingrese el id a buscar: ")
    elemento = obtener_por_id(registros, id_buscar)
    if elemento:
        print(f'''\n            ID:             {elemento.get('id','Clave no encontrada')}\n            Nombre:         {elemento.get('nombre','Clave no encontrada')}\n            Apellido:       {elemento.get('apellido', 'clave erronea')}\n            Telefono:       {elemento.get('telefono','clave erronea')}\n            Direccion:      {elemento.get('direccion','Clave no encontrada')}\n            Tipo Usuario:   {elemento.get('tipo','Clave no encontrada')}\n            ''')
        return
    print('NO SE ENCONTRÓ EL ID: ', id_buscar)


def validar_usuario(id_buscar):
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede validar porque no hay registros')
        return False
    elemento = obtener_por_id(registros, id_buscar)
    if elemento:
        return {
            'id': elemento.get('id', 'clave no encontrada'),
            'nombre': elemento.get('nombre', 'clave no encontrada'),
            'apellido': elemento.get('apellido', 'clave no encontrada'),
            'telefono': elemento.get('telefono', 'clave no encontrada'),
            'direccion': elemento.get('direccion', 'clave no encontrada'),
        }
    return False


def actualizar_usuario():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede actualizar porque no hay registros')
        return
    listar_usuario()
    id_buscar = validar_entero("Ingrese el id a actualizar: ")
    elemento = obtener_por_id(registros, id_buscar)
    if not elemento:
        print('NO SE ENCONTRÓ EL ID: ', id_buscar)
        return
    op_actualizar = validar_menu('\n                                    1. Nombre.\n                                    2. Apellido.\n                                    3. Telefono.\n                                    4. Direccion\n                                    5. Tipo de usuario\n                                    6. Cancelar  \n                                        ', 1, 6)
    if op_actualizar == 1:
        elemento['nombre'] = validar_texto('Ingrese el nombre: ', 1, 20)
    elif op_actualizar == 2:
        elemento['apellido'] = validar_texto('Ingrese el nombre: ', 1, 20)
    elif op_actualizar == 3:
        elemento['telefono'] = validar_entero('Ingrese su numero de telefono: ')
    elif op_actualizar == 4:
        elemento['direccion'] = validar_texto('Ingrese la dirección de residencia del usuario: ', 1, 50)
    elif op_actualizar == 5:
        tipo_id = validar_menu('\n                                            Seleccion el tipo de usuario:\n                                            1. Residente\n                                            2. Administrador\n                                            ', 1, 2)
        elemento['tipo'] = transformar_tipo(tipo_id)
    elif op_actualizar == 6:
        print('Operación cancelada!')
    guardar(NOMBRE_ARCHIVO, registros)
    print('DATO ACTUALIZADO!')


def eliminar_usuario():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede actualizar porque no hay registros')
        return
    listar_usuario()
    id_buscar = validar_entero("Ingrese el id a eliminar: ")
    elemento = obtener_por_id(registros, id_buscar)
    if elemento:
        print(f"{elemento.get('nombre','clave no encontrada')} ya no esta entre nosotros!")
        registros.remove(elemento)
        guardar(NOMBRE_ARCHIVO, registros)
        return
    print('NO SE ENCONTRÓ EL ID: ', id_buscar)