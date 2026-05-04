import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Byron")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.BLUE + "Texto en color azul")

#Funciones en python
#Byron Bolaj
def greet():
    #Función que muestra el saludo ¡Hola amigo! por pantalla.
    print('¡Hola Amigo!')
    return

greet() 