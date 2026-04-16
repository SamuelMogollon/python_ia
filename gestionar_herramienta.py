from gestionar_json import cargar, guardar, generar_id, obtener_por_id
from validaciones import validar_menu, validar_entero, validar_texto
from gestionar_categoria import validar_categoria, listar_categoria
from transformaciones import transformar_estado

# Las variables globales se definen al principio del codigo y siempre en MAYUSCULAS
NOMBRE_ARCHIVO = 'herramientas.json'



def guardar_herramienta():
    registros = cargar(NOMBRE_ARCHIVO)
    diccionario = {
        'id': generar_id(registros),
        'nombre': validar_texto('Ingrese el nombre: ', 1, 20)
    }
    listar_categoria()
    id_categoria = validar_entero('Ingrese el id de la categoria: ')
    while validar_categoria(id_categoria) == False:
        id_categoria = validar_entero('Error, Categoria no encontrada. Intente nuevamente: ')
    diccionario['categoria'] = validar_categoria(id_categoria)
    diccionario['cantidad'] = validar_entero('Selecciona la cantidad disponible de esta herramienta: ')
    estado_id = validar_menu('\n                                            Seleccion una de las 3 opciones del estado de una herramienta:\n                                            1. Activa\n                                            2. Fuera de servicio\n                                            3. Reparación\n                                            ', 1, 3)
    diccionario['estado'] = transformar_estado(estado_id)
    diccionario['precio'] = validar_entero('Ingrese el valor que le costo la herramienta: ')
    registros.append(diccionario)
    guardar(NOMBRE_ARCHIVO, registros)
    print('DATOS GUARDADOS CORRECTAMENTE!')

def listar_herramienta():
    registros=cargar(NOMBRE_ARCHIVO)
    for elemento in registros:
        print(f'''
            ****************************
            ID:             {elemento.get('id','Clave no encontrada')}
            Nombre:         {elemento.get('nombre','Clave no encontrada')}
            Id Categoria:   {elemento.get('categoria', 'clave erronea').get('id','Clave no encontrada')}
            Categoria:      {elemento.get('categoria','clave erronea').get('categoria','Clave nombre categoria no encontrada')}
            Cantidad:       {elemento.get('cantidad','Cantidad no encontrada')}
            Estado:         {elemento.get('estado','Clave no encontrada')}
            Precio:         {elemento.get('precio','Clave no encontrada')}
            ''')

def validar_herramienta(id_buscar):
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede validar porque no hay registros')
        return False
    elemento = obtener_por_id(registros, id_buscar)
    if elemento:
        return {
            'id': elemento.get('id', 'clave no encontrada'),
            'nombre': elemento.get('nombre', 'clave no encontrada'),
            'categoria': elemento.get('categoria', 'clave no encontrada').get('categoria', 'clave no encontrada'),
            'estado': elemento.get('estado', 'clave no encontrada'),
            'precio': elemento.get('precio', 'clave no encontrada'),
            'cantidad': elemento.get('cantidad', 'clave no encontrada')
        }
    return False

def buscar_herramienta():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede buscar porque no hay registros')
        return
    id_buscar = validar_entero("Ingrese el id a buscar: ")
    elemento = obtener_por_id(registros, id_buscar)
    if elemento:
        print(f'''\n            ************************************************************\n            ID:             {elemento.get('id','Clave no encontrada')}\n            Nombre:         {elemento.get('nombre','Clave no encontrada')}\n            ID Categoria:   {elemento.get('categoria', 'clave erronea').get('id','Clave no encontrada')}\n            Categoria:      {elemento.get('categoria','clave erronea').get('categoria','Clave nombre categoria no encontrada')}\n            Cantidad:       {elemento.get('cantidad','Cantidad no encontrada')}\n            Estado:         {elemento.get('estado','Clave no encontrada')}\n            Precio:         {elemento.get('precio','Clave no encontrada')}\n                    ''')
        return
    print('NO SE ENCONTRÓ EL ID: ', id_buscar)

def actualizar_herramienta():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede actualizar porque no hay registros')
        return
    listar_herramienta()
    id_buscar = validar_entero("Ingrese el id a actualizar: ")
    elemento = obtener_por_id(registros, id_buscar)
    if not elemento:
        print('NO SE ENCONTRÓ EL ID: ', id_buscar)
        return
    op_actualizar = validar_menu('\n                                    1. Nombre.\n                                    2. Categoria.\n                                    3. Estado.\n                                    4. Precio\n                                    5. Cantidad\n                                    6. Cancelar  \n                                        ', 1, 6)
    if op_actualizar == 1:
        elemento['nombre'] = validar_texto('Ingrese el nombre: ', 1, 20)
    elif op_actualizar == 2:
        listar_categoria()
        id_categoria = validar_entero('Ingrese el id de la categoria: ')
        while validar_categoria(id_categoria) == False:
            id_categoria = validar_entero('Error, categoria no encontrada. Intente nuevamente: ')
        elemento['categoria'] = validar_categoria(id_categoria)
    elif op_actualizar == 3:
        estado_id = validar_menu('\n                                        Seleccion una de las 3 opciones del estado de una herramienta:\n                                        1. Activa\n                                        2. Fuera de servicio\n                                        3. Reparación\n                                        ', 1, 3)
        elemento['estado'] = transformar_estado(estado_id)
    elif op_actualizar == 4:
        elemento['precio'] = validar_entero('Ingrese el valor que le costo la herramienta: ')
    elif op_actualizar == 5:
        elemento['cantidad'] = validar_entero('Selecciona la cantidad disponible de esta herramienta: ')
    elif op_actualizar == 6:
        print('Operación cancelada!')
    guardar(NOMBRE_ARCHIVO, registros)
    print('DATO ACTUALIZADO!')

def eliminar_herramienta():
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede actualizar porque no hay registros')
        return
    listar_herramienta()
    id_buscar = validar_entero("Ingrese el id a eliminar: ")
    elemento = obtener_por_id(registros, id_buscar)
    if elemento:
        print(f"{elemento.get('nombre','clave no encontrada')} ya no esta entre nosotros!")
        registros.remove(elemento)
        guardar(NOMBRE_ARCHIVO, registros)
        return
    print('NO SE ENCONTRÓ EL ID: ', id_buscar)
