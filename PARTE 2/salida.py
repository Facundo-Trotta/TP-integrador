import funcion
def mostrar_inicio(lista_usuarios, lista_transferencias):
    """
    Muestra el mensaje de bienvenida al usuario.
    """
    print("Bienvenido a King of servis")
    print("Usuarios cargados:", len(lista_usuarios))
    print("Transferencias cargadas:", len(lista_transferencias))
    print("------------------------------------")

def mostrar_menu_cliente():
    """
    MUESTRA EL MENU DE OPCIONES DEL SISTEMA 
    """
    print("----------------------------------------------------")
    print("[1] datos personales")
    print("[2] transferir dinero")
    print("[3] mostrar historial de transferencias")
    print("[0] Salir")
    print("----------------------------------------------------")

def mostrar_menu_administrador():
    """
    MUESTRA EL MENU DE OPCIONES DEL SISTEMA 
    """
    print("----------------------------------------------------")
    print("[1] agregar usuario")
    print("[2] eliminar usuario")
    print("[3] mostrar las mejores transferencias")
    print("[0] Salir")
    print("----------------------------------------------------")

def mostrar_mensaje(mensaje):
    """
    Muestra un mensaje en pantalla.
    """
    print(mensaje)

def mostrar_usuario(usuario_logueado):
    if usuario_logueado != None:
        print("Bienvenido", usuario_logueado["nombre_usuario"])
        print("Saldo disponible:", usuario_logueado["saldo"])
        print("Rol:", usuario_logueado["rol"])
def mostrar_datos_personales(usuario):
    """
    Muestra los datos personales del usuario, excepto su clave.
    """
    print("Nombre de usuario:", usuario["nombre_usuario"])
    print("Saldo:", usuario["saldo"])
    print("CBU:", usuario["cbu"])
    print("Alias:", usuario["alias"])
    print("Nombre:", usuario["nombre"])
    print("Apellido:", usuario["apellido"])
    print("DNI:", usuario["dni"])
    print("Fecha de nacimiento:", usuario["fecha_nacimiento"])
    edad = funcion.calcular_edad(usuario["fecha_nacimiento"])
    print("Edad:", edad)
    print("------------------------------------")

def mostrar_historial(transferencias):
    """
    Muestra las transferencias del usuario.
    """
    if len(transferencias) == 0:
        print("No hay transferencias registradas.")

    else:
        print("--------- HISTORIAL DE TRANSFERENCIAS ---------")

        for i in range(len(transferencias)):
            print("CBU origen:", transferencias[i]["cbu_origen"])
            print("CBU destino:", transferencias[i]["cbu_destino"])
            print("Monto:", transferencias[i]["monto"])
            print("Fecha:", transferencias[i]["fecha"])
            print("------------------------------------")

def mostrar_estadisticas(total, mayor, menor, promedio):
    """_summary_

    Args:
        total (_type_): _description_
        mayor (_type_): _description_
        menor (_type_): _description_
        promedio (_type_): _description_
    """
    print("------------------------------------")
    print("ESTADISTICAS DE TRANSFERENCIAS")
    print("Monto total:", total)
    print("Transferencia mas alta:", mayor)
    print("Transferencia mas baja:", menor)
    print("Promedio:", promedio)
    print("------------------------------------")

def mostrar_mejores_transferencias(lista_transferencias):
    """_summary_

    Args:
        lista_transferencias (_type_): _description_
    """
    if len(lista_transferencias) == 0:
        print("No hay transferencias para mostrar.")
    else:
        print("===== TOP 5 MEJORES TRANSFERENCIAS =====")
        cantidad = 5
        if len(lista_transferencias) < cantidad:
            cantidad = len(lista_transferencias)
        for i in range(cantidad):
            transferencia = lista_transferencias[i]
            print("Transferencia:", i + 1)
            print("CBU origen:", transferencia["cbu_origen"])
            print("CBU destino:", transferencia["cbu_destino"])
            print("Monto: $", transferencia["monto"])
            print("Fecha:", transferencia["fecha"])
            print("--------------------------------")