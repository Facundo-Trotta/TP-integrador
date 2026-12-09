import salida

def buscar_usuario(lista_usuarios, nombre_usuario):
    """
    Busca un usuario por su nombre de usuario.

    Returns:
        dict: Diccionario del usuario encontrado o None.
    """

    for i in range(len(lista_usuarios)):
        if lista_usuarios[i]["nombre_usuario"] == nombre_usuario:
            return lista_usuarios[i]

    return None

def iniciar_sesion(lista_usuarios):
    """
    Solicita las credenciales y valida el inicio de sesión.
    """

    nombre_usuario = input("Ingrese nombre de usuario: ")
    usuario = buscar_usuario(lista_usuarios, nombre_usuario)

    if usuario != None:
        clave = input("Ingrese contraseña: ")

        if usuario["clave"] == clave:
            return usuario

    salida.mostrar_mensaje("Usuario o contraseña incorrectos.")

    return None