# GRUPO DE PROYECTO (JESSICA - EVELINA - JENNY)


usuarios = [["grupo2025", "12345"]]
clientes = []
categorias = []
productos = []
ventas = []

categoria_id = 1
producto_id = 1
venta_id = 1

# iniciando sesion

def login():
    print("** INICIO DE SESIÓN **")
    intentos = 3
    while intentos > 0:
        usuario = input("Usuario: ")
        clave = input("Contraseña: ")
        for usuario_ingresa in usuarios:
            if usuario_ingresa[0] == usuario and usuario_ingresa[1] == clave:
                print(f"\nBienvenido, {usuario}!\n")
                return True
        intentos -= 1
        print(f"Usuario o clave incorrectos. Intentos restantes: {intentos}")
    print("Demasiados intentos.")
    return False

# REALIZANDO CRUD

def agregar_usuario():
    nombre = input("Nuevo usuario: ")
    clave = input("Contraseña: ")
    usuarios.append([nombre, clave])
    print("Usuario agregado.\n")

def mostrar_usuarios():
    for indice, usuario in enumerate(usuarios):
        print(f"{indice+1}. {usuario[0]}")
    print()

def editar_usuario():
    mostrar_usuarios()
    indice = int(input("Número de usuario a editar: ")) - 1
    if 0 <= indice < len(usuarios):
        nombre = input("Nuevo nombre: ")
        clave = input("Nueva clave: ")
        usuarios[indice] = [nombre, clave]
        print("Usuario editado.\n")

def eliminar_usuario():
    mostrar_usuarios()
    indice = int(input("Número de usuario a eliminar: ")) - 1
    if 0 <= indice < len(usuarios):
        usuarios.pop(indice)
        print("Usuario eliminado.\n")

def menu_usuarios():
    while True:
        print("** USUARIOS **")
        print("1. Agregar\n2. Mostrar\n3. Editar\n4. Eliminar\n5. Volver")
        opcion = input("Opción: ")
        if opcion == "1":
            agregar_usuario()
        elif opcion == "2":
            mostrar_usuarios()
        elif opcion == "3":
            editar_usuario()
        elif opcion == "4":
            eliminar_usuario()
        elif opcion == "5":
            break

# CRUD A CLIENTES

def agregar_cliente():
    nombres = input("Nombres: ")
    apellidos = input("Apellidos: ")
    dni = input("DNI: ")
    direccion = input("Dirección: ")
    celular = input("Celular: ")
    clientes.append([nombres, apellidos, dni, direccion, celular])
    print("Cliente agregado.\n")

def mostrar_clientes():
    for indice, cliente in enumerate(clientes):
        print(f"{indice+1}. {cliente[0]} - {cliente[1]} - {cliente[2]} - {cliente[3]} - {cliente[4]}")
    print()

def editar_cliente():
    mostrar_clientes()
    indice = int(input("Número del cliente a editar: ")) - 1
    if 0 <= indice < len(clientes):
        nombres = input("Nuevos Nombres: ")
        apellidos = input("Nuevos Apellidos: ")
        dni = input("Nuevo DNI: ")
        direccion = input("Nueva Dirección: ")
        celular = input("Nuevo Celular: ")
        clientes[indice] = [nombres, apellidos ,dni, direccion, celular]
        print("Cliente editado.\n")

def eliminar_cliente():
    mostrar_clientes()
    indice = int(input("Número del cliente a eliminar: ")) - 1
    if 0 <= indice < len(clientes):
        clientes.pop(indice)
        print("Cliente eliminado.\n")

def menu_clientes():
    while True:
        print("** CLIENTES **")
        print("1. Agregar\n2. Mostrar\n3. Editar\n4. Eliminar\n5. Volver")
        opcion = input("Opción: ")
        if opcion == "1":
            agregar_cliente()
        elif opcion == "2":
            mostrar_clientes()
        elif opcion == "3":
            editar_cliente()
        elif opcion == "4":
            eliminar_cliente()
        elif opcion == "5":
            break

#  CRUD A CATEGORÍAS

def agregar_categoria():
    global categoria_id
    nombre = input("Nombre de la categoría: ")
    categorias.append([categoria_id, nombre])
    categoria_id += 1
    print("Categoría agregada.\n")

def mostrar_categorias():
    for c in categorias:
        print(f"ID: {c[0]} - {c[1]}")
    print()

def editar_categoria():
    mostrar_categorias()
    id_edit = int(input("ID de categoría a editar: "))
    for c in categorias:
        if c[0] == id_edit:
            c[1] = input("Nuevo nombre: ")
            print("Categoría editada.\n")
            return
    print("No encontrada.\n")

def eliminar_categoria():
    mostrar_categorias()
    id_del = int(input("ID a eliminar: "))
    for i, c in enumerate(categorias):
        if c[0] == id_del:
            categorias.pop(i)
            print("Eliminada.\n")
            return

def menu_categorias():
    while True:
        print("** CATEGORÍAS **")
        print("1. Agregar\n2. Mostrar\n3. Editar\n4. Eliminar\n5. Volver")
        op = input("Opción: ")
        if op == "1":
            agregar_categoria()
        elif op == "2":
            mostrar_categorias()
        elif op == "3":
            editar_categoria()
        elif op == "4":
            eliminar_categoria()
        elif op == "5":
            break

# CRUD A PRODUCTOS

def agregar_producto():
    global producto_id
    nombre = input("Nombre del producto: ")
    precio = float(input("Precio: "))
    mostrar_categorias()
    id_cat = int(input("ID de categoría: "))
    productos.append([producto_id, nombre, precio, id_cat])
    producto_id += 1
    print("Producto agregado.\n")

def mostrar_productos():
    for p in productos:
        nombre_cat = next((c[1] for c in categorias if c[0] == p[3]), "Sin categoría")
        print(f"ID: {p[0]} | {p[1]} | S/ {p[2]} | Categoría: {nombre_cat}")
    print()

def editar_producto():
    mostrar_productos()
    id_edit = int(input("ID del producto a editar: "))
    for p in productos:
        if p[0] == id_edit:
            p[1] = input("Nuevo nombre: ")
            p[2] = float(input("Nuevo precio: "))
            mostrar_categorias()
            p[3] = int(input("Nuevo ID de categoría: "))
            print("Producto editado.\n")
            return

def eliminar_producto():
    mostrar_productos()
    id_del = int(input("ID a eliminar: "))
    for i, p in enumerate(productos):
        if p[0] == id_del:
            productos.pop(i)
            print("Producto eliminado.\n")
            return

def menu_productos():
    while True:
        print("** PRODUCTOS **")
        print("1. Agregar\n2. Mostrar\n3. Editar\n4. Eliminar\n5. Volver")
        op = input("Opción: ")
        if op == "1":
            agregar_producto()
        elif op == "2":
            mostrar_productos()
        elif op == "3":
            editar_producto()
        elif op == "4":
            eliminar_producto()
        elif op == "5":
            break

# CRUD A VENTAS 

def agregar_venta():
    global venta_id
    mostrar_clientes()
    nombre_cliente = input("Nombre del cliente: ")
    mostrar_productos()
    id_prod = int(input("ID del producto vendido: "))
    cantidad = int(input("Cantidad: "))

    producto = next((p for p in productos if p[0] == id_prod), None)
    if producto:
        total = producto[2] * cantidad
        ventas.append([venta_id, nombre_cliente, producto[1], cantidad, total])
        venta_id += 1
        print("Venta registrada.\n")
    else:
        print("Producto no encontrado.\n")

def mostrar_ventas():
    for v in ventas:
        print(f"ID: {v[0]} | Cliente: {v[1]} | Producto: {v[2]} | Cantidad: {v[3]} | Total: S/ {v[4]}")
    print()

def menu_ventas():
    while True:
        print("** VENTAS **")
        print("1. Registrar venta\n2. Mostrar ventas\n3. Volver")
        op = input("Opción: ")
        if op == "1":
            agregar_venta()
        elif op == "2":
            mostrar_ventas()
        elif op == "3":
            break

# MENÚ PRINCIPAL

def menu_principal():
    while True:
        print("** MENÚ PRINCIPAL **")
        print("1. Usuarios")
        print("2. Clientes")
        print("3. Categorías")
        print("4. Productos")
        print("5. Ventas")
        print("6. Salir")
        op = input("Opción: ")
        if op == "1":
            menu_usuarios()
        elif op == "2":
            menu_clientes()
        elif op == "3":
            menu_categorias()
        elif op == "4":
            menu_productos()
        elif op == "5":
            menu_ventas()
        elif op == "6":
            print("Hasta luego!")
            break
        else:
            print("Opción inválida.\n")

# === INICIO ===
if login():
    menu_principal()
else:
    exit()