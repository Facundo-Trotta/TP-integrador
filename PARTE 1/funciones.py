from datetime import datetime

fecha = datetime.now().strftime("%d/%m/%Y %H:%M")

def validar_clave(usuario):
    """
    Valida la clave del usuario con 3 intentos.
    """

    intentos = 0
    clave_valida = False

    while intentos < 3 and clave_valida == False:

        clave = input("Ingrese su clave: ")

        if clave == usuario["clave"]:
            clave_valida = True
        else:
            intentos += 1
            print("Clave incorrecta.")

    return clave_valida

def transferir_dinero(usuario, cbu_destino, alias, monto, lista_cbu_destino, lista_montos, lista_fechas):
    """
    Realiza una transferencia y actualiza el saldo.
    """

    usuario["saldo"] -= monto

    fecha = datetime.now().strftime("%d/%m/%Y")

    lista_cbu_destino.append(cbu_destino)
    lista_montos.append(monto)
    lista_fechas.append(fecha)

    return True


