import entrada
import salida 
import funciones 


def ejecuta_menu(usuario_data, lista_cbu_destino, lista_montos, lista_fechas):
    """
    Ejecuta el menú principal del sistema.

    Args:
        usuario_data (_type_): _description_
        lista_cbu_destino (_type_): _description_
        lista_montos (_type_): _description_
        lista_fechas (_type_): _description_
    """
    opcion = -1    
    while opcion != 0:
        salida.mostrar_menu()
        opcion = entrada.ingresar_entero("Ingrese una opción: ", "Error, ingrese una opción válida: ", 0, 3)
        if opcion == 0:
            salida.mostrar_mensaje("Gracias por utilizar nuestro sistema de venta virtual de componentes electronicos")
            pass

        elif opcion == 1:
            salida.mostrar_datos_personales(usuario_data)
        if opcion == 2:
            if funciones.validar_clave(usuario_data):
                alias = entrada.pedir_string("Ingrese el alias del destinatario: ", "Error, ingrese un alias válido: ", 6, 16, True)
                cbu_destino = entrada.ingresar_cbu("Ingrese el CBU de destino: ", "Error, ingrese un CBU válido: ")
                monto = entrada.ingresar_entero("Ingrese el monto a transferir: ", "Error, ingrese un monto válido: ", 1, usuario_data["saldo"])
                funciones.transferir_dinero(usuario_data, cbu_destino, alias, monto, lista_cbu_destino, lista_montos, lista_fechas)
                salida.mostrar_transferencia_aceptada(monto, usuario_data)
            else:
                salida.mostrar_mensaje("Error, pasaste los intentos permitidos, no se puede realizar la transferencia.")
                pass
        if opcion == 3:
            salida.mostrar_transferencias(usuario_data, lista_cbu_destino, lista_montos, lista_fechas)
        