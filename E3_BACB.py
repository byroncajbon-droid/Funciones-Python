import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Byron")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.BLUE + "Texto en color azul")

#Funciones en python
#Byron Bolaj

def factorial(n):
    #Función que calcula el factorial de un número entero positivo.
    #Parámetros
    #n: Es un entero positivo.
    #Devuelve el factorial de n.
    
    tmp = 1
    for i in range(n):
        tmp *= i+1
    return tmp

print(factorial(4))
print(factorial(20))