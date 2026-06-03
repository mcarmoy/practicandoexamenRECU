from colorama import Fore

def leer_archivo(ruta):
    """
    Función que lee el contenido de un archivo de texto
    y lo muestra por pantalla en color verde.
    ruta: path del archivo a leer
    """

    with open(ruta, 'r') as f:
        contenido = f.read()
    print(Fore.GREEN + contenido)

if __name__ == '__main__':
    leer_archivo('datos.txt')