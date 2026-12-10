from datetime import datetime
import random
import archivos
import salida
import menu
import entrada

def calcular_edad(fecha_nacimiento: str) -> int:
    """
    Calcula la edad de una persona a partir de su fecha de nacimiento.
    """
    fecha_nacimiento = datetime.strptime(fecha_nacimiento, "%d-%m-%Y")
    fecha_actual = datetime.now()

    edad = fecha_actual.year - fecha_nacimiento.year

    if (fecha_actual.month, fecha_actual.day) < (fecha_nacimiento.month, fecha_nacimiento.day):
        edad -= 1

    return edad

def buscar_usuario_alias(lista_usuarios, alias):
    """
    Busca un usuario por su alias.
    """
    usuario_encontrado = None

    for i in range(len(lista_usuarios)):
        if lista_usuarios[i]["rol"] == "cliente":
            if lista_usuarios[i]["alias"] == alias:
                usuario_encontrado = lista_usuarios[i]

    return usuario_encontrado

def transferir_dinero(usuario, destinatario, monto, lista_transferencias, lista_usuarios):
    """
    Realiza una transferencia y actualiza los saldos
    y los archivos JSON.
    """
    usuario["saldo"] = usuario["saldo"] - monto
    destinatario["saldo"] = destinatario["saldo"] + monto

    transferencia = {"cbu_origen": usuario["cbu"], "cbu_destino": destinatario["cbu"], "monto": monto, "fecha": datetime.now().strftime("%d-%m-%Y %H:%M:%S")}
    lista_transferencias.append(transferencia)
    archivos.guardar_json("PARTE 2/usuarios.json", lista_usuarios)
    archivos.guardar_json("PARTE 2/transferencias.json", lista_transferencias)
    return True

def filtrar_transferencias(usuario, lista_transferencias):
    """
    Filtra las transferencias donde participó el usuario.
    """
    transferencias_usuario = []
    for i in range(len(lista_transferencias)):
        if lista_transferencias[i]["cbu_origen"] == usuario["cbu"] or lista_transferencias[i]["cbu_destino"] == usuario["cbu"]:
            transferencias_usuario.append(lista_transferencias[i])
    return transferencias_usuario

def calcular_total_transferencias(transferencias):
    """
    Calcula el monto total de las transferencias.
    """
    total = 0

    for i in range(len(transferencias)):
        total = total + transferencias[i]["monto"]

    return total

def calcular_mayor_menor(transferencias):
    """
    Calcula la transferencia mayor y menor.
    """
    if len(transferencias) == 0:
        return None
    mayor = transferencias[0]["monto"]
    menor = transferencias[0]["monto"]

    for i in range(len(transferencias)):
        if transferencias[i]["monto"] > mayor:
            mayor = transferencias[i]["monto"]

        if transferencias[i]["monto"] < menor:
            menor = transferencias[i]["monto"]

    return [mayor, menor]


def calcular_promedio_transferencias(transferencias):
    """
    Calcula el promedio de las transferencias.
    """
    if len(transferencias) == 0:
        return 0

    total = calcular_total_transferencias(transferencias)
    promedio = total / len(transferencias)

    return promedio

def generar_cbu(lista_usuarios):
    cbu = "0"
    for i in range(21):
        digito = random.randint(0, 9)
        cbu = cbu + str(digito)

    repetido = True

    while repetido:
        repetido = False

        for i in range(len(lista_usuarios)):
            if lista_usuarios[i]["rol"] == "cliente":
                if lista_usuarios[i]["cbu"] == cbu:
                    repetido = True

        if repetido:
            cbu = "0"
            for i in range(21):
                digito = random.randint(0, 9)
                cbu = cbu + str(digito)

    return cbu

def agregar_usuario(lista_usuarios):
    usuario_nuevo = menu.ingresar_datos_usuario(lista_usuarios)
    confirmacion = input("¿Desea guardar este usuario? (si/no): ")

    if confirmacion == "si" or confirmacion == "SI":
        lista_usuarios.append(usuario_nuevo)
        archivos.guardar_json("PARTE 2/usuarios.json", lista_usuarios)
        salida.mostrar_mensaje("Usuario registrado correctamente.")
    else:
        salida.mostrar_mensaje("Registro cancelado.")

def eliminar_usuario(lista_usuarios):
    nombre_usuario = entrada.pedir_string("Ingrese el usuario que desea eliminar: ", "Error, ingrese un usuario válido: ", 6, 18, False, True)
    usuario_encontrado = None
    for i in range(len(lista_usuarios)):
        if lista_usuarios[i]["nombre_usuario"] == nombre_usuario:
            if lista_usuarios[i]["rol"] == "cliente":
                usuario_encontrado = lista_usuarios[i]
    if usuario_encontrado == None:
        salida.mostrar_mensaje("Usuario no encontrado o no es un cliente.")
    else:
        salida.mostrar_mensaje("Datos del usuario:")
        for dato in usuario_encontrado:
            if dato != "clave":
                salida.mostrar_mensaje(dato + ": " + str(usuario_encontrado[dato]))
        confirmacion = input("¿Desea eliminar este usuario? (si/no): ")
        if confirmacion == "si" or confirmacion == "SI":
            nombre_archivo = usuario_encontrado["nombre_usuario"] + ".json"
            archivos.guardar_json(nombre_archivo, usuario_encontrado)
            lista_usuarios.remove(usuario_encontrado)
            archivos.guardar_json("usuarios.json", lista_usuarios)
            salida.mostrar_mensaje("Usuario eliminado correctamente.")

ASC = True
DESC = False

def ordenar_lista_diccionarios(lista: list, clave: str, criterio=ASC) -> bool:
    if type(lista) == list and len(lista) > 0 and type(clave) == str and len(clave) > 0 and type(criterio) == bool:

        for izq in range(len(lista) - 1):
            for der in range(izq + 1, len(lista)):
                if (criterio == ASC and lista[izq].get(clave, 0) > lista[der].get(clave, 0)) or (criterio == DESC and lista[izq].get(clave, 0) < lista[der].get(clave, 0)):
                    intercambiar_datos(lista, izq, der)

        return True
    else:
        return False


def intercambiar_datos(lista: list, izq: int, der: int) -> None:
    aux_izq = lista[izq]
    lista[izq] = lista[der]
    lista[der] = aux_izq