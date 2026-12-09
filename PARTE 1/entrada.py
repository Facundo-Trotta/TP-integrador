def ingresar_entero(mensaje : str, ERROR : str, minima : int, maxima : int) -> int:
    """
    Solicita una opción del menú con parametros y los valida

    Returns:
        int: Opción válida ingresada por el usuario.
    """
    valido = False
    while not valido:
        opcion = input(mensaje)
        es_entero = True
        if len(opcion) == 0:
            es_entero = False
        else:
            for i in range(len(opcion)):
                if opcion[i] < "0" or opcion[i] > "9":
                    es_entero = False

        if es_entero:
            opcion = int(opcion)

            if minima <= opcion and opcion <= maxima:
                valido = True
            else:
                print(ERROR)

        else:
            print(ERROR)
    return opcion

def pedir_string(mensaje, mensaje_error, minimo, maximo, permitir_especiales=False):
    """
    Solicita un string y valida su longitud y caracteres permitidos.

    Args:
        mensaje (str): Mensaje para solicitar el dato.
        mensaje_error (str): Mensaje de error.
        minimo (int): Cantidad mínima de caracteres.
        maximo (int): Cantidad máxima de caracteres.
        permitir_especiales (bool): Permite puntos, guiones y guion bajo.

    Returns:
        str: String validado.
    """
    nametag = input(mensaje)
    valido = False

    while not valido:
        valido = len(nametag) >= minimo and len(nametag) <= maximo

        for i in range(len(nametag)):
            caracter = nametag[i]

            if not ((caracter >= "a" and caracter <= "z") or
                    (caracter >= "A" and caracter <= "Z") or
                    caracter in "ñÑáéíóúÁÉÍÓÚ "):

                if permitir_especiales:
                    if caracter not in "._-":
                        valido = False
                else:
                    valido = False

        if not valido:
            print(mensaje_error)
            nametag = input(mensaje)

    return nametag

def ingresar_cbu(mensaje : str, ERROR : str):
    """ 
    Solicita un CBU y valida su formato.

    Args:
        mensaje (str): Mensaje para solicitar el CBU.
        ERROR (str): Mensaje de error.

    Returns:
        str: CBU validado.
    """
    cbu = input(mensaje)

    while True:
        valido = len(cbu) == 22 and cbu[0] == "0"

        for i in range(len(cbu)):
            if cbu[i] < "0" or cbu[i] > "9":
                valido = False

        if valido:
            break
        else:
            print(ERROR)
            cbu = input("Ingrese CBU: ")

    return cbu

def ingresar_clave(mensaje : str = "Ingrese clave : ", ERROR : str = "Error, ingrese una clave valida : "):
    """
    Solicita una clave y valida su formato.
    
    Args:
        mensaje (str): Mensaje para solicitar la clave.
        ERROR (str): Mensaje de error.
    Returns:
        str: Clave validada.
    """
    clave = input(mensaje)
    while True:
        mayuscula = False
        especial = False
        for i in range(len(clave)):
            if clave[i] >= "A" and clave[i] <= "Z":
                mayuscula = True
            if clave[i] in "!@#$%^&*()_+-=":
                especial = True
        if len(clave) >= 6 and len(clave) <= 18 and mayuscula and especial:
            break
        else:
            print(ERROR)
            clave = input("Ingrese clave: ")

    return clave


