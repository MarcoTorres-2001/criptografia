# Torres Martínez Marco Antonio
# Hernández Peláez Jesus Dario

import os
import time
import tkinter as tk
from tkinter import messagebox
from colorama import Fore, Style

import colorama
colorama.init()

op = None # True = Cifrar | False = Descifrar
mc = None # Mensaje/Criptograma
clave = None # Clave


#Verifica que tanto la clave como el mensaje/criptograma sólo se componga de letras
def verificador(cadena, tipo):

    global mc
    global clave
    nuevaC = ""

    for caracter in cadena:
        if ord(caracter) >= ord('A') and ord(caracter) <= ord('Z'): # Si es una letra mayuscula
            nuevaC += caracter  # Dejarla como está
        elif ord(caracter) >= ord('a') and ord(caracter) <= ord('z'):  # Si es una letra minúscula
            nuevaC += caracter.upper()  # Convertir a mayúscula
        else:  # Si no es una letra
            return True # Error = Verdadero
    
    if tipo:
        clave = nuevaC
    else:
        mc = nuevaC

    return False # Error = Falso
        
# Ventana para seleccionar si desea cifrar o descifrar
def vPrincipal():
    ventanaP = tk.Tk()
    ventanaP.title("Vigenere")

    ventanaP.resizable(False, False)

    ventanaP.attributes('-toolwindow', True)

    etiqueta = tk.Label(ventanaP, text="Accion: ")
    etiqueta.pack(pady=10)

    botones_frame = tk.Frame(ventanaP)
    botones_frame.pack(pady=10)

    def cifrado():
        global op
        op = True
        ventanaP.destroy()

    def descifrado():
        global op
        op = False
        ventanaP.destroy()

    boton1 = tk.Button(botones_frame, text="Cifrar", command=cifrado)
    boton1.grid(row=0, column=0, padx=10)

    boton2 = tk.Button(botones_frame, text="Descifrar", command=descifrado)
    boton2.grid(row=0, column=1, padx=10)

    ventanaP.mainloop()

# Ventana para ingresar la clave y el mensaje o criptograma
def vSecundaria():
    ventanaS = tk.Tk()

    ventanaS.resizable(False, False)

    ventanaS.attributes('-toolwindow', True)

    titulo = ""
    etiqueta = ""

    if op:
        titulo = "Cifrar"
        etiqueta = "Mensaje:"
    else:
        titulo = "Descifrar"
        etiqueta = "Criptograma:"

    ventanaS.title(titulo)

    etiquetaC = tk.Label(ventanaS, text="Clave:")
    etiquetaC.grid(row=0, column=0, padx=10, pady=10)
    
    entradaC = tk.Entry(ventanaS)
    entradaC.grid(row=0, column=1, padx=10, pady=10)
    

    etiquetaMC = tk.Label(ventanaS, text=etiqueta)
    etiquetaMC.grid(row=1, column=0, padx=10, pady=10)
    
    entradaMC = tk.Entry(ventanaS)
    entradaMC.grid(row=1, column=1, padx=10, pady=10)
    
    # Función para capturar los datos y cerrar la ventana secundaria (se ejecuta al dar clic en aceptar)
    def aceptar():
        global clave
        global mc
        clave = entradaC.get()
        mc = entradaMC.get()

        if clave == "" or mc == "":
            messagebox.showerror("Entrada vacia", "No se aceptan entradas vacias")
            return

        errorC = verificador(clave, True)
        errorMC = verificador(mc, False)

        if errorC or errorMC:
            messagebox.showerror("Caracteres no alfabeticos invalidos", "No se aceptan caracteres numericos, especiales, con acentos, tildes, dieresis, cedillas, etc. ni espacios")
        else:
            ventanaS.destroy()

    aceptar_button = tk.Button(ventanaS, text="Aceptar", command=aceptar)
    aceptar_button.grid(row=2, column=0, columnspan=2, pady=10)

    ventanaS.mainloop()

def genMatriz():
    # Crear una lista vacía para almacenar las letras
    letras = []

    # Recorrer el rango de códigos ASCII para las letras mayúsculas
    for i in range(ord('A'), ord('Z') + 1):
        # Convertir el código ASCII a una letra y agregarla a la lista
        letras.append(chr(i))
    
    # Matriz: Lista de lista
    matriz = [letras]

    # Genera la matriz con corrimientos circulares a la izquierda
    for i in range(0, 25):
        desp = matriz[i][1:] + [matriz[i][0]]
        matriz.append(desp)
    
    # Devuelve la matriz con todos los alfabetos posibles
    return matriz

# Imprime el mensaje/criptograma, la clave, la matriz y el resultado de cifrar/descifrar
def verMatriz(matriz, fila, columna, numLetra, resultado):
    os.system("cls")

    if op:
        print(Style.RESET_ALL + "Mensaje: ", end="")
    else:
        print(Style.RESET_ALL + "Criptograma: ", end="")

    # Resalta con color rojo la letra del mensaje/criptograma que se está recorriendo
    for i in range(0, len(mc)):
        if i == numLetra:
            print(Fore.RED + Style.BRIGHT + mc[i], end="")
        else:
            print(Style.RESET_ALL + mc[i], end="")

    print(Style.RESET_ALL + "\tClave: ", end="")

    # Resalta con color rojo la letra de la clave que se está recorriendo
    for i in range(0, len(clave)):
        if i == numLetra % len(clave):
            print(Fore.RED + Style.BRIGHT + clave[i], end="")
        else:
            print(Style.RESET_ALL + clave[i], end="")

    print("\n")

    # Resalta con color rojo la fila y columna correspondientes de la matriz, y con verde la intersección
    for i in range(0, len(matriz)):
        for j in range(0, len(matriz[i])):
            if i == fila or j == columna:
                if i == fila and j == columna:
                    if op or (not op and columna == 0):
                        print(Fore.GREEN + Style.BRIGHT + matriz[i][j], end=" ")
                    else:
                        print(Fore.RED + Style.BRIGHT + matriz[i][j], end=" ")
                elif i == fila and j == 0:
                    if not op:
                        print(Fore.GREEN + Style.BRIGHT + matriz[i][j], end=" ")
                    else:
                        print(Fore.RED + Style.BRIGHT + matriz[i][j], end=" ")
                else:
                    print(Fore.RED + Style.BRIGHT + matriz[i][j], end=" ")
            else:
                print(Style.RESET_ALL + matriz[i][j], end=" ")
        print()

    print()

    if op:
        print(Style.RESET_ALL + "Criptograma: ", end="")
    else:
        print(Style.RESET_ALL + "Mensaje: ", end="")

    # Resalta en verde el resultado
    print(Fore.GREEN + resultado + "\n")

    # Espera para recorrer la siguiente letra
    time.sleep(4)

# Cifrado Vigenere
def cifrar(matriz):
    # Inicializa cadena vacía
    criptograma = ""
    # Recorre letra por letra del mensaje
    for i in range(0, len(mc)):
        # El ascci del caracter menos el ascci de la primera letra del alfabeto (A) se usa como índice
        fila = ord(mc[i]) - ord('A')
        # La clave puede ser más chica que el mensaje, y por tanto que el recorrido, por lo que se usan modulos para no sobrepasar el rango
        columna = ord(clave[i % len(clave)]) - ord('A')
        criptograma += matriz[fila][columna]
        # Manda a imprimir la matriz en cada iteración
        verMatriz(matriz, fila, columna, i, criptograma)

# Descifrado Vigenere
def descifrar(matriz):
    # Inicializa cadena vacía
    mensaje = ""
    # Recorre letra por letra el criptograma
    for i in range(0, len(mc)):
        # La columna está dada de la misma forma que en el cifrado
        columna = ord(clave[i % len(clave)]) - ord('A')
        # Inicializa el índice de la fila en 0
        fila = 0
        # Recorre la columna hasta encontrar la fila donde la letra coincide con el criptograma
        for j in range(0, ord('Z') - ord('A') + 1):
            if matriz[j][columna] == mc[i]:
                fila = j
                break
        # La letra del mensaje original corresponde a la primera letra de la fila encontrada
        mensaje += matriz[fila][0]
        # Manda a imprimir la matriz en cada iteración
        verMatriz(matriz, fila, columna, i, mensaje)

# Flujo principal
vPrincipal()
if op == None:
    print("Se ha interrumpido la ejecucion")
else:
    vSecundaria()
    if mc == None or clave == None:
        print("Se ha interrumpido la ejecucion")
    else:
        matriz = genMatriz()
        if op:
            cifrar(matriz)
        else:
            descifrar(matriz)
