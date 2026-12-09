def mostrar_menu():
    """
    MUESTRA EL MENU DE OPCIONES DEL SISTEMA 
    """
    print("----------------------------------------------------")
    print("[1] datos personales")
    print("[2] transferir dinero")
    print("[3] mostrar historial de transferencias")
    print("[0] Salir")
    print("----------------------------------------------------")

def mostrar_datos_personales(usuario_data):
    """
    Muestra los datos personales del usuario.
    """
    print(f"Usuario : {usuario_data['nombre_usuario']}")
    print(f"Saldo : {usuario_data['saldo']}")
    print(f"CBU : {usuario_data['cbu']}")
    print(f"Alias : {usuario_data['alias']}")
    print(f"Nombre : {usuario_data['nombre']}")
    print(f"Apellido : {usuario_data['apellido']}")
    print(f"DNI : {usuario_data['dni']}")
    print(f"Edad : {usuario_data['edad']}")
    print("----------------------------------------------------")

def mostrar_mensaje(mensaje : str) -> None:
    """
    Muestra un mensaje en la consola.
    """
    print(mensaje)

def mostrar_transferencia_aceptada(monto, usuario_data):
    """ 
    Muestra un mensaje indicando que la transferencia fue realizada correctamente.
    """
    print("----------------------------------------------------")
    print("Transferencia realizada correctamente.")
    print(f"Importe transferido: ${monto}")
    print(f"Saldo restante: ${usuario_data['saldo']}")

def mostrar_transferencias(usuario_data, lista_cbu_destino, lista_montos, lista_fechas):
    """
    Muestra el historial de transferencias realizadas.
    """
    for i in range(len(lista_cbu_destino)):
        print(f"TRANSFERENCIA NRO: {i + 1}")
        print(f"CBU ORIGEN : {usuario_data['cbu']}")
        print(f"CBU DESTINO : {lista_cbu_destino[i]}")
        print(f"MONTO : $ {lista_montos[i]}")
        print(f"FECHA : {lista_fechas[i]}")
        print("----------------------------------------------------")

