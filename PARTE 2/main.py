import archivos
import salida
import login
import menu

def main():
    """
    Inicia el programa y carga los datos almacenados.
    """
    lista_usuarios = archivos.cargar_datos("PARTE 2/usuarios.json")
    lista_transferencias = archivos.cargar_datos("PARTE 2/transferencias.json")

    salida.mostrar_inicio(lista_usuarios, lista_transferencias)

    usuario_logueado = login.iniciar_sesion(lista_usuarios, 3, 3)

    if usuario_logueado == None:
        salida.mostrar_mensaje("ACCESO DENEGADO AL SISTEMA.")
    else:
        menu.ejecutar_menu_usuario(usuario_logueado, lista_usuarios, lista_transferencias)


main()