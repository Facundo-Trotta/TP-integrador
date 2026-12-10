from login import *

#PRUEBA DE COMO USAR LA HERRAMIENTA DE LOGIN

#Al usar un hash las contraseñas no seran visibles en la lista, para codificar cualquier dato se usa la funcion codificar_dato()
# print(codificar_dato("hola123"))#Hash del texto "hola123"
# print(codificar_dato("mariano"))#Hash del texto "mariano"

#NOTA --> Si quieren algo más profesional que sha256 a la hora de codificar una clave (aunque un poco más complicado) pueden utilizar bcrypt, busquen "bcrypt hash python" para más info, cambiar la función codificar_dato() para que use brcypt (OPCIONAL)
#NOTA, asegurarse de tener instalado los modulos (hashlib y getpass) --> Deberian venir por defecto en python

#LISTAS DE USUARIOS (HARDCODEADAS PARA PRUEBA) --> En su tp debe cargarse desde un archivo .json
#Para saber la clave desencriptada de cada usuario visualizar el archivo contraseñas.txt
#NOTA --> Cada vez que creen un usuario anotense la clave en un .txt porque se les va a olvidar.

lista_usuarios = [
    {
        "nombre_usuario": "juan_perez",
        "clave": "ff55ea1f43b01bbbdf0406ddfce11461c59eae5f3d03746211a9f1e63ec219f9",
        "saldo": 50000.75,
        "cbu": "0104332181960013389083",
        "alias": "juan.perez",
        "nombre": "Juan",
        "apellido": "Perez",
        "dni": 30123456,
        "fecha_nacimiento": "1997-03-14",
        "rol": "cliente"
    },
    {
        "nombre_usuario": "maria_gomez",
        "clave": "debbbc7b0008eab9faadb377a9a5fec8a18f21183c6848ad21ba8c9234cfdf45",
        "saldo": 125300.5,
        "cbu": "0863794026542351161559",
        "alias": "maria.gomez",
        "nombre": "Maria",
        "apellido": "Gomez",
        "dni": 28456789,
        "fecha_nacimiento": "1994-05-22",
        "rol": "cliente"
    },
    {
        "nombre_usuario": "lucas_fernandez",
        "clave": "f77d4e75ae70350a1f806febe26f1ff8b8ea3a0786a077fcafbe7e180d0f3dec",
        "saldo": 8900.0,
        "cbu": "0407816184959310341316",
        "alias": "lucas.fernandez",
        "nombre": "Lucas",
        "apellido": "Fernandez",
        "dni": 35789123,
        "fecha_nacimiento": "2002-01-09",
        "rol": "cliente"
    },
    {
        "nombre_usuario": "ana_lopez",
        "clave": "c4b38848354bf65ad789c6f8eaca5b7df8cc521456245f58a2a6cc76473561b7",
        "saldo": 230000.0,
        "cbu": "0475255341928327648350",
        "alias": "ana.lopez",
        "nombre": "Ana",
        "apellido": "Lopez",
        "dni": 40112233,
        "fecha_nacimiento": "2005-08-30",
        "rol": "cliente"
    },
    {
        "nombre_usuario": "admin_root",
        "clave": "0e89aeec58a274797fd430c35a04364e7d0d0646c3371412d80d641c3fdb08d9",
        "rol": "administrador"
    },
    {
        "nombre_usuario": "admin_sistema",
        "clave": "0cb24e951e36b70ec514011c6b90d9f195c3add74a2ca0ef17f6ad505aef6ce5",
        "rol": "administrador"
    }
]

#RECUERDEN QUE ANTES DE LLAMAR AL INICIAR SESION DEBEN CARGAR LA LISTA DE USUARIOS Y DE TRANSFERENCIAS DE LOS ARCHIVOS .json.

#BILLETERA
usuario = iniciar_sesion(lista_usuarios,3,3)

if usuario == None:
    print("ACCESO DENEGADO AL SISTEMA, PRUEBE MÁS TARDE")
else:
    limpiar_consola()
    print("Bienvenido al sistema")
    print(f"nombre_usuario = {usuario.get("nombre_usuario")}")
    print(f"rol = {usuario.get("rol")}")
    if usuario.get("rol") == "cliente":
        print("MENU CLIENTE")
    else:
        print("MENU ADMINISTRADOR")
