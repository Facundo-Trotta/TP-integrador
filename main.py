import archivos
import salida

def main():
    """
    Inicia el programa y carga los datos almacenados.
    """

    lista_usuarios = archivos.cargar_datos("usuarios.json")
    lista_transferencias = archivos.cargar_datos("transferencias.json")
    salida.mostrar_inicio(lista_usuarios, lista_transferencias)


main()