# Torres Martínez Marco Antonio
# Hernández Peláez Jesus Dario

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding
from os import urandom
import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox
        
op = None # True = Cifrar | False = Descifrar
archivo = None # Almacena archivo a descifrar
tllave = None # Almacena el tamaño de la llave
claved = None # Almacena la clave para descifrar (para cifrar se genera automáticamente)

# Ventana para seleccionar si Cifrar o Descifrar
def vPrincipal():
    ventanaP = tk.Tk()
    ventanaP.title("AES")

    ventanaP.resizable(False, False)

    ventanaP.attributes('-toolwindow', True)

    etiqueta = tk.Label(ventanaP, text="Accion: ")
    etiqueta.pack(pady=10)

    botones_frame = tk.Frame(ventanaP)
    botones_frame.pack(pady=10)

    def cifrado():
        global op, archivo
        op = True
        archivo = filedialog.askopenfilename()
        if archivo.split(".")[-1] == "txt":
            ventanaP.destroy()
        else:
            messagebox.showerror("Archivo inválido", "Sólo se aceptan archivos *.txt")

    def descifrado():
        global op, archivo
        op = False
        archivo = filedialog.askopenfilename()
        if archivo.split(".")[-1] == "enc":
            ventanaP.destroy()
        else:
            messagebox.showerror("Archivo inválido", "Sólo se aceptan archivos *.enc")

    boton1 = tk.Button(botones_frame, text="Cifrar", command=cifrado)
    boton1.grid(row=0, column=0, padx=10)

    boton2 = tk.Button(botones_frame, text="Descifrar", command=descifrado)
    boton2.grid(row=0, column=1, padx=10)

    ventanaP.mainloop()

# Ventana para seleccionar el tamaño de la clave (para cifrar)
def vSecundaria():
    ventanaS = tk.Tk()

    ventanaS.resizable(False, False)

    ventanaS.attributes('-toolwindow', True)

    ventanaS.title("Bits llave")

    etiqueta = tk.Label(ventanaS, text="Bits llave: ")
    etiqueta.pack(pady=10)

    botones_frame = tk.Frame(ventanaS)
    botones_frame.pack(pady=10)

    def bytes128():
        global tllave
        tllave = 16
        ventanaS.destroy()

    def bytes192():
        global tllave
        tllave = 24
        ventanaS.destroy()

    def bytes256():
        global tllave
        tllave = 32
        ventanaS.destroy()

    boton1 = tk.Button(botones_frame, text="128", command=bytes128)
    boton1.grid(row=1, column=0, padx=10)

    boton2 = tk.Button(botones_frame, text="192", command=bytes192)
    boton2.grid(row=1, column=1, padx=10)

    boton2 = tk.Button(botones_frame, text="256", command=bytes256)
    boton2.grid(row=1, column=2, padx=10)

    ventanaS.mainloop()

# Ventana para ingresar la clave (para descifrar)
def vSecundariad():
    ventanaS = tk.Tk()

    ventanaS.resizable(False, False)

    ventanaS.attributes('-toolwindow', True)

    ventanaS.title("Bytes llave")

    etiquetaC = tk.Label(ventanaS, text="Clave:")
    etiquetaC.grid(row=0, column=0, padx=10, pady=10)
    
    entradaC = tk.Entry(ventanaS)
    entradaC.grid(row=0, column=1, padx=10, pady=10)
    
    def aceptar():
        global claved
        claved = entradaC.get()

        if claved == "":
            messagebox.showerror("Entrada vacia", "No se aceptan entradas vacias")
            return
        
        ventanaS.destroy()

    aceptar_button = tk.Button(ventanaS, text="Aceptar", command=aceptar)
    aceptar_button.grid(row=2, column=0, columnspan=2, pady=10)

    ventanaS.mainloop()

# Ventana para mostrar la clave y permite copiarla
def ventanaC(clave):
    ventana_clave = tk.Tk()

    ventana_clave.resizable(False, False)

    ventana_clave.attributes('-toolwindow', True)

    ventana_clave.title("Clave de Cifrado")

    etiqueta = tk.Label(ventana_clave, text="Archivo cifrado, La clave es:")
    etiqueta.pack(pady=10)

    clave_str = clave.hex()
    clave_label = tk.Label(ventana_clave, text=clave_str, wraplength=300)
    clave_label.pack(pady=10)

    # Botón para copiar la clave al portapapeles
    def copiar_clave():
        ventana_clave.clipboard_clear()
        ventana_clave.clipboard_append(clave_str)
        ventana_clave.update()
        messagebox.showinfo("Éxito", "Clave copiada al portapapeles")

    boton_copiar = tk.Button(ventana_clave, text="Copiar clave", command=copiar_clave)
    boton_copiar.pack(pady=10)

    ventana_clave.mainloop()

# Cifrado AES CBC
def cifrar():
    global archivo
    # Genera la clave aleatoria del tamaño elegido
    clave = urandom(tllave)
    # Lee el archivo
    with open(archivo, 'rb') as file:
        file_data = file.read()
    
    iv = urandom(16)  # Vector de inicialización aleatorio
    # Cifrado AES CBC
    cipher = Cipher(algorithms.AES(clave), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()

    # Agregar relleno (padding) al contenido antes de cifrar
    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(file_data) + padder.finalize()
    encrypted_data = encryptor.update(padded_data) + encryptor.finalize()
    encrypted_data = iv + encrypted_data

    num = str(tllave * 8)
    # Genera archivo cifrado
    with open(archivo + '.' + num + '.enc', 'wb') as file:
        file.write(encrypted_data)
    
    ventanaC(clave)

# Descifrado AES CBC
def descifrar():
    global archivo, claved
    try:
        # Leer la clave ingresada
        clave = bytes.fromhex(claved)

        # Leer el archivo cifrado
        with open(archivo, 'rb') as file:
            encrypted_data = file.read()

        # Extraer el IV (primeros 16 bytes del archivo)
        iv = encrypted_data[:16]
        encrypted_data = encrypted_data[16:]

        # Configurar el descifrador
        cipher = Cipher(algorithms.AES(clave), modes.CBC(iv), backend=default_backend())
        decryptor = cipher.decryptor()

        # Descifrar los datos
        decrypted_padded_data = decryptor.update(encrypted_data) + decryptor.finalize()

        # Remover el relleno (padding)
        unpadder = padding.PKCS7(128).unpadder()
        decrypted_data = unpadder.update(decrypted_padded_data) + unpadder.finalize()

        # Crear un nuevo nombre para el archivo descifrado
        nuevo_nombre = archivo.replace('.enc', '.dec.txt')

        # Escribir el archivo descifrado
        with open(nuevo_nombre, 'wb') as file:
            file.write(decrypted_data)

        print(f"Archivo descifrado guardado como {nuevo_nombre}")
        messagebox.showinfo("Éxito", f"Archivo descifrado guardado como {nuevo_nombre}")

    except Exception as e:
        print(f"Error al descifrar: {e}")
        messagebox.showerror("Error", "Error al descifrar el archivo.")

# Flujo principal
vPrincipal()
if op == None or archivo == None or archivo == "":
    print("Se ha interrumpido la ejecucion")
else:
    if op:
        vSecundaria()
        if tllave == None:
            print("Se ha interrumpido la ejecucion")
        else:
            cifrar()
    else:
        vSecundariad()
        if claved == None:
            print("Se ha interrumpido la ejecucion")
        else:
            descifrar()