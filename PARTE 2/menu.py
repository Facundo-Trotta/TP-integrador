import salida
import entrada
import funcion
import login

def ejecutar_transferencia(usuario, lista_usuarios, lista_transferencias):
    """
    Solicita los datos y realiza una transferencia.
    """
    alias = entrada.pedir_string("Ingrese el alias del destinatario: ", "Error, alias inválido: ", 6, 16, True)
    destinatario = funcion.buscar_usuario_alias(lista_usuarios, alias)

    if destinatario == None:
        salida.mostrar_mensaje("No existe un usuario con ese alias.")
    elif destinatario["cbu"] == usuario["cbu"]:
        salida.mostrar_mensaje("No puede transferir dinero a usted mismo.")
    else:
        monto = entrada.ingresar_monto("Ingrese el monto a transferir: ","Error, monto inválido: ",1,usuario["saldo"])
        salida.mostrar_mensaje("Destinatario: " + destinatario["nombre"] + " " + destinatario["apellido"])
        salida.mostrar_mensaje("Monto: " + str(monto))
        confirmacion = input("¿Desea confirmar la transferencia? (si/no): ")

        if confirmacion == "si" or confirmacion == "SI":
            funcion.transferir_dinero(usuario, destinatario, monto, lista_transferencias, lista_usuarios)
            salida.mostrar_mensaje("Transferencia realizada correctamente.")

        else:
            salida.mostrar_mensaje("Transferencia cancelada.")

def ingresar_datos_usuario(lista_usuarios):
    usuario = entrada.pedir_string("Ingrese su usuario: ", "Error, ingrese un usuario válido. Mínimo 6 caracteres: ", 6,  18, False, True)
    clave = entrada.ingresar_clave("Ingrese su clave : ", "Error, ingrese una clave valida, Debe tener al menos una mayúscula y al menos un carácter especial  : ")
    saldo = entrada.ingresar_entero("Ingrese su saldo: ", "Error, ingrese un saldo válido: ", 0, 1000000)
    cbu = funcion.generar_cbu(lista_usuarios)
    alias = entrada.pedir_string("Ingrese su alias: ", "Error, ingrese un alias válido: ", 6, 16, True)
    while alias == usuario:
        salida.mostrar_mensaje("El alias no puede ser igual al nombre de usuario. Por favor, ingrese un alias diferente.")
        alias = entrada.pedir_string("Ingrese su alias: ", "Error, ingrese un alias válido: ", 6, 16, True)
    nombre = entrada.pedir_string("Ingrese su nombre: ", "Error, ingrese un nombre válido: ", 3, 20)
    apellido = entrada.pedir_string("Ingrese su apellido: ", "Error, ingrese un apellido válido: ", 3, 20)
    dni = entrada.ingresar_entero("Ingrese su DNI: ", "Error, ingrese un DNI válido: ", 1000000, 99999999)
    fecha_nacimiento = entrada.ingresar_fecha_nacimiento()

    usuario_data = {
    "nombre_usuario": usuario,
    "clave": login.codificar_dato(clave),
    "saldo": saldo,
    "cbu": cbu,
    "alias": alias,
    "nombre": nombre,
    "apellido": apellido,
    "dni": dni,
    "fecha_nacimiento": fecha_nacimiento,
    "rol": "cliente",
}

    return usuario_data

def mostrar_mejores_transferencias(lista_transferencias):

    funcion.ordenar_lista_diccionarios(
        lista_transferencias, "monto", funcion.DESC
    )

    salida.mostrar_mejores_transferencias(lista_transferencias)

def ejecutar_menu_usuario(usuario, lista_usuarios, lista_transferencias):
    """
    Ejecuta el menú correspondiente según el rol.
    """
    if usuario["rol"] == "cliente":
        ejecutar_menu_cliente(usuario, lista_usuarios, lista_transferencias)

    elif usuario["rol"] == "administrador":
        ejecutar_menu_administrador(usuario, lista_usuarios, lista_transferencias)

def ejecutar_menu_cliente(usuario, lista_usuarios, lista_transferencias):
    """
    Muestra las opciones disponibles para el cliente.
    """
    opcion = -1
    while opcion != 0:
        salida.mostrar_menu_cliente()
        opcion = entrada.ingresar_entero("Ingrese una opción: ", "Error, ingrese una opción válida: ", 0, 3)
        if opcion == 0:
            salida.mostrar_mensaje("Gracias por utilizar nuestro sistema")
            pass
        elif opcion == 1:
            salida.mostrar_datos_personales(usuario)
        elif opcion == 2:
            ejecutar_transferencia(usuario, lista_usuarios, lista_transferencias)
        elif opcion == 3:
            transferencias_usuario = funcion.filtrar_transferencias(usuario, lista_transferencias)
            salida.mostrar_historial(transferencias_usuario)
            total = funcion.calcular_total_transferencias(transferencias_usuario)
            promedio = funcion.calcular_promedio_transferencias(transferencias_usuario)
            if len(transferencias_usuario) == 0:
                mayor = 0
                menor = 0
            else:
                estadisticas = funcion.calcular_mayor_menor(transferencias_usuario)
                mayor = estadisticas[0]
                menor = estadisticas[1]

            salida.mostrar_estadisticas(total, mayor, menor, promedio)


def ejecutar_menu_administrador(usuario, lista_usuarios, lista_transferencias):
    """
    Muestra las opciones disponibles para el administrador.
    """
    opcion = -1
    while opcion != 0:
        salida.mostrar_menu_administrador()
        opcion = entrada.ingresar_entero("Ingrese una opción: ", "Error, ingrese una opción válida: ", 0, 3)
        if opcion == 0:
            salida.mostrar_mensaje("Gracias por utilizar nuestro sistema")
        elif opcion == 1:
            funcion.agregar_usuario(lista_usuarios)
        elif opcion == 2:
            funcion.eliminar_usuario(lista_usuarios)
        elif opcion == 3:
            mostrar_mejores_transferencias(lista_transferencias)