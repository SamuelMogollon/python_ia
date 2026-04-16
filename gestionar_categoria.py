from validaciones import validar_menu, validar_texto, validar_entero
from gestionar_json import cargar, guardar, generar_id, obtener_por_id


NOMBRE_ARCHIVO = 'categorias.json'


def guardar_categoria():
    registros = cargar(NOMBRE_ARCHIVO)
    diccionario = {
        'id': generar_id(registros),
        'nombre': validar_texto('Ingrese la categoria de la herramienta: ', 1, 30)
    }
    registros.append(diccionario)
    guardar(NOMBRE_ARCHIVO, registros)
    print('DATOS GUARDADOS CORRECTAMENTE!')


def listar_categoria():
    registros = cargar(NOMBRE_ARCHIVO)
    for elemento in registros:
        print(f'''\n            *********************************************************\n            id:             {elemento.get('id','clave erronea')}\n            categoria:      {elemento.get('nombre','clave erronea')}\n            ''')


def buscar_categoria():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede buscar porque no hay registros')
        return
    id_buscar = validar_entero("Ingrese el id a buscar: ")
    elemento = obtener_por_id(registros, id_buscar)
    if elemento:
        print(f'''\n                    ****************************\n                    ID:             {elemento.get('id','clave erronea')}\n                    Categoria:      {elemento.get('nombre','clave erronea')}\n                    ''')
        return
    print('NO SE ENCONTRÓ EL ID: ', id_buscar)


def validar_categoria(id_buscar):
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        # mantener el comportamiento previo: imprimir y devolver False
        print('No se puede validar porque no hay registros')
        return False
    elemento = obtener_por_id(registros, id_buscar)
    if elemento:
        return {'id': elemento.get('id', 'clave no encontrada'), 'categoria': elemento.get('nombre', 'clave no encontrada')}
    return False


def actualizar_categoria():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede actualizar porque no hay registros')
        return
    listar_categoria()
    id_buscar = validar_entero("Ingrese el id a actualizar: ")
    elemento = obtener_por_id(registros, id_buscar)
    if not elemento:
        print('NO SE ENCONTRÓ EL ID: ', id_buscar)
        return
    op_actualizar = validar_menu('\n                                    1. Nombre Categoria.\n                                    2. Cancelar   \n                                        ', 1, 2)
    if op_actualizar == 1:
        elemento['nombre'] = validar_texto('Ingrese la categoria: ', 1, 20)
    elif op_actualizar == 2:
        print('Operación cancelada!')
    guardar(NOMBRE_ARCHIVO, registros)
    print('DATO ACTUALIZADO!')


def eliminar_categoria():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede eliminar porque no hay registros')
        return
    listar_categoria()
    id_buscar = validar_entero("Ingrese el id a eliminar: ")
    elemento = obtener_por_id(registros, id_buscar)
    if elemento:
        print(f"{elemento.get('nombre','clave no encontrada')} ya no esta entre nosotros!")
        registros.remove(elemento)
        guardar(NOMBRE_ARCHIVO, registros)
        return
    print('NO SE ENCONTRÓ EL ID: ', id_buscar)