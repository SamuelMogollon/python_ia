from gestionar_json import cargar
from validaciones import validar_menu, validar_entero
from gestionar_herramienta import listar_herramienta


def stock_minimo():
    registros = cargar('herramientas.json')
    if not registros:
        print('No se puede buscar porque no hay registros')
        return
    stock = validar_entero("Ingrese la cantidad stock minimo que se encuentre disponible en las herramientas que desea buscar: ")
    resultados = [e for e in registros if int(e.get('cantidad', 0)) <= stock]
    if not resultados:
        print('NO SE ENCONTRÓ NINGÚN STOCK CON ESA CANTIDAD MINIMA: ', stock)
        return
    for elemento in resultados:
        print(f'''\n                    ****************************\n                    ID:             {elemento.get('id','Clave no encontrada')}\n                    Nombre:         {elemento.get('nombre','Clave no encontrada')}\n                    Id Categoria:   {elemento.get('categoria', 'clave erronea').get('id','Clave no encontrada')}\n                    Categoria:      {elemento.get('categoria','clave erronea').get('categoria','Clave nombre categoria no encontrada')}\n                    Cantidad:       {elemento.get('cantidad','Cantidad no encontrada')}\n                    Estado:         {elemento.get('estado','Clave no encontrada')}\n                    Precio:         {elemento.get('precio','Clave no encontrada')}\n                    ''')

def activos_completados():
    registros = cargar('prestamos.json')
    if not registros:
        print('No se puede buscar porque no hay registros')
        return
    op = validar_menu('\n                        1. En proceso\n                        2. Completados\n                        ', 1, 2)
    if op == 1:
        resultados = [e for e in registros if e.get('estado') == 'En proceso']
        if not resultados:
            print('NO SE ENCONTRO NINGUN PRESTAMO EN ESTADO DE: EN PROCESO')
            return
        for elemento in resultados:
            print(f'''\n                            ****************************\n                            ID:             {elemento.get('id','Clave no encontrada')}\n                            Usuario:        {elemento.get('usuario','Clave no encontrada').get('nombre','clave no encontrada')}\n                            ID Usuario:     {elemento.get('usuario', 'clave erronea').get('id','Clave no encontrada')}\n                            Herramienta:    {elemento.get('herramienta','clave erronea').get('nombre','Clave no encontrada')}\n                            ID Herramienta: {elemento.get('herramienta','Clave no encontrada').get('id','Clave no encontrada')}\n                            Fecha Inicio:   {elemento.get('fecha_inicio','Clave no encontrada')}\n                            Fecha Entrega:  {elemento.get('fecha_final','Clave no encontrada')}\n                            Estado:         {elemento.get('estado','Clave no encontrada')}\n                            Observaciones:  {elemento.get('observaciones','Clave no encontrada')}\n                            ''')
    else:
        resultados = [e for e in registros if e.get('estado') in ('Aceptada', 'Rechazada')]
        if not resultados:
            print('NO SE ENCONTRÓ NINGUN PRESTAAMO EN ESTADO: COMPLETADA O RECHAZADA')
            return
        for elemento in resultados:
            print(f'''\n                            ****************************\n                            ID:             {elemento.get('id','Clave no encontrada')}\n                            Usuario:        {elemento.get('usuario','Clave no encontrada').get('nombre','clave no encontrada')}\n                            ID Usuario:     {elemento.get('usuario', 'clave erronea').get('id','Clave no encontrada')}\n                            Herramienta:    {elemento.get('herramienta','clave erronea').get('nombre','Clave no encontrada')}\n                            ID Herramienta: {elemento.get('herramienta','Clave no encontrada').get('id','Clave no encontrada')}\n                            Fecha Inicio:   {elemento.get('fecha_inicio','Clave no encontrada')}\n                            Fecha Entrega:  {elemento.get('fecha_final','Clave no encontrada')}\n                            Estado:         {elemento.get('estado','Clave no encontrada')}\n                            Observaciones:  {elemento.get('observaciones','Clave no encontrada')}\n                            ''')

def historial_usuarios():
    registros = cargar('prestamos.json')
    if not registros:
        print('No hay registros en este momento')
        return
    id_usuario = validar_entero('Ingrese el id de su Usuario. Si no lo conoce contacte al administrador: ')
    resultados = [e for e in registros if e.get('usuario', {}).get('id') == id_usuario]
    if not resultados:
        print('No se encontraron prestamos para el usuario indicado.')
        return
    for elemento in resultados:
        print(f'''\n                    ****************************\n                    ID:             {elemento.get('id','Clave no encontrada')}\n                    Usuario:        {elemento.get('usuario','Clave no encontrada').get('nombre','clave no encontrada')}\n                    ID Usuario:     {elemento.get('usuario', 'clave erronea').get('id','Clave no encontrada')}\n                    Herramienta:    {elemento.get('herramienta','clave erronea').get('nombre','Clave no encontrada')}\n                    ID Herramienta: {elemento.get('herramienta','Clave no encontrada').get('id','Clave no encontrada')}\n                    Fecha Inicio:   {elemento.get('fecha_inicio','Clave no encontrada')}\n                    Fecha Entrega:  {elemento.get('fecha_final','Clave no encontrada')}\n                    Estado:         {elemento.get('estado','Clave no encontrada')}\n                    Observaciones:  {elemento.get('observaciones','Clave no encontrada')}\n                    ''')

def herramienta_mas_usada():
    herramientas_list=cargar('herramientas.json')
    resultados=[]
    contador=0
    registros= cargar('prestamos.json')
    if not registros:
        print('No hay registros en este momento')
    else:
        for i_herramientas in herramientas_list:
            contador=0
            for i_prestamos in registros:
                if i_herramientas['id']==i_prestamos['herramienta']['id']:
                    contador+=1
            if contador>0:
                resultados.append(f"{i_herramientas['id']}, {i_herramientas['nombre']} = {contador}\n")
    print(*resultados, sep="")

def usuario_mas_usado():
    usuarios_list=cargar('usuarios.json')
    resultados=[]
    contador=0
    registros= cargar('prestamos.json')
    if not registros:
        print('No hay registros en este momento')
    else:
        for i_usuario in usuarios_list:
            contador=0
            for i_prestamos in registros:
                if i_usuario['id']==i_prestamos['usuario']['id']:
                    contador+=1
            if contador>0:
                resultados.append(f"{i_usuario['id']}, {i_usuario['nombre']} {i_usuario['apellido']} = {contador}\n")
    print(*resultados, sep="")
        





