import entrada as i
import menu
import salida


salida.mostrar_mensaje("Bienvenido a King of servis")
salida.mostrar_mensaje("Somos una billetera virtual que gestiona tu dinero de forma simple.")
salida.mostrar_mensaje("nuestro objetivo es poder realizar transferencias entre usuarios de forma simple y dinamica")
salida.mostrar_mensaje("")



usuario = i.pedir_string("Ingrese su usuario : ", "Error, ingrese un usuario valido te permite minimo 6 hasta 18 caracteres : ",6 , 18)
clave = i.ingresar_clave("Ingrese su clave : ", "Error, ingrese una clave valida, Debe tener al menos una mayúscula y al menos un carácter especial  : ")
saldo = i.ingresar_entero("Ingrese su saldo : ", "Error, ingrese un saldo valido : ", 0, 1000000)
cbu = i.ingresar_cbu("Ingrese su CBU : ", "Error, ingrese un CBU valido : ")
alias = i.pedir_string("Ingrese su alias : ", "Error, ingrese un alias valido : ", 6, 16 ,True)
nombre = i.pedir_string("Ingrese su nombre : ", "Error, ingrese un nombre valido : ", 3, 20)
apellido = i.pedir_string("Ingrese su apellido : ", "Error, ingrese un apellido valido : ", 3, 20)
dni = i.ingresar_entero("Ingrese su DNI : ", "Error, ingrese un DNI valido : ", 1000000, 99999999)
edad = i.ingresar_entero("Ingrese su edad : ", "Error, ingrese una edad valida mayor de edad : ", 18, 120)

usuario_data = {
    "nombre_usuario": usuario,
    "clave": clave,
    "saldo": saldo,
    "cbu": cbu,
    "alias": alias,
    "nombre": nombre,
    "apellido": apellido,
    "dni": dni,
    "edad": edad
}
lista_cbu_destino = []
lista_montos = []
lista_fechas = []

def main():
    menu.ejecuta_menu(usuario_data, lista_cbu_destino, lista_montos, lista_fechas)
main()




