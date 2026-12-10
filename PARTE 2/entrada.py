from datetime import datetime
def ingresar_entero(mensaje : str, ERROR : str, minima : float, maxima : float) -> float:
    """
    Solicita una opción del menú con parametros y los valida

    Returns:
        float: Opción válida ingresada por el usuario.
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
def ingresar_monto(mensaje: str, ERROR: str, minima: float, maxima: float) -> float:
    """
    Solicita un número decimal y valida que esté dentro del rango.
    """
    valido = False

    while not valido:
        numero = input(mensaje)
        es_decimal = True
        puntos = 0

        if len(numero) == 0:
            es_decimal = False
        else:
            for i in range(len(numero)):
                if numero[i] == ".":
                    puntos += 1
                elif numero[i] < "0" or numero[i] > "9":
                    es_decimal = False
            if puntos > 1 or numero[0] == "." or numero[len(numero) - 1] == ".":
                es_decimal = False
        if es_decimal:
            numero = float(numero)
            if minima <= numero and numero <= maxima:
                valido = True
            else:
                print(ERROR)
        else:
            print(ERROR)
    return numero

def pedir_string(mensaje, mensaje_error, minimo, maximo, permitir_especiales=False, permitir_numeros=False):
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
                    caracter in "ñÑáéíóúÁÉÍÓÚ " or
                    (permitir_numeros and caracter >= "0" and caracter <= "9")):

                if permitir_especiales:
                    if caracter not in "._-":
                        valido = False
                else:
                    valido = False

        if not valido:
            print(mensaje_error)
            nametag = input(mensaje)

    return nametag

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
            clave = input(mensaje)

    return clave

def ingresar_fecha_nacimiento():
    dia = ingresar_entero("Ingrese el día de nacimiento en numero: ", "Día inválido.", 1, 31)
    mes = ingresar_entero("Ingrese el mes de nacimiento en numero: ", "Mes inválido.", 1, 12)
    anio = ingresar_entero("Ingrese el año de nacimiento en numero: ", "Año inválido.", 1906, 2008)

    fecha = str(dia) + "-" + str(mes) + "-" + str(anio)

    return fecha
