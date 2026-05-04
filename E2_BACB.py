import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Byron")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.BLUE + "Texto en color azul")

#Funciones en python
#Byron Bolaj

def greet(nombre):
    #Función que muestra un saludo por pantalla.
    #Parámetros
    #nombre: Nombre del usuario
    #Devuelve el saludo ¡Hola nombre!.
    print('¡Hola ' + nombre +'!')
    return

greet('Mark Axpuac')
greet('Chicoy Cuc')