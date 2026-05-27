# Proyecto de Cifrado: AES-CBC y Vigenère

Aplicación desarrollada en Python que implementa dos algoritmos de criptografía con interfaz gráfica usando **Tkinter**:

1. **AES en modo CBC (Cipher Block Chaining)** para cifrado moderno de archivos.
2. **Cifrado clásico de Vigenère** con representación visual paso a paso del proceso.

Autores:

- Torres Martínez Marco Antonio
- Hernández Peláez Jesús Darío

---

# Contenido del proyecto

```text
src/
├── AES-CBC.py      # Implementación de AES-CBC para archivos
└── Vigenere.py     # Implementación del cifrado Vigenère
```

---

# Requisitos

Instalar las dependencias necesarias:

```bash
pip install cryptography colorama
```

Bibliotecas utilizadas:

- `tkinter` → Interfaces gráficas
- `cryptography` → Implementación AES
- `colorama` → Colores en consola para Vigenère
- `os`
- `time`

---

# AES-CBC.py

Implementa cifrado y descifrado de archivos utilizando **AES (Advanced Encryption Standard)** en modo **CBC**.

## Características

- Interfaz gráfica para seleccionar operación.
- Soporta cifrado AES con claves de:

  - 128 bits
  - 192 bits
  - 256 bits

- Generación automática de clave aleatoria.
- Uso de IV (Initialization Vector) aleatorio.
- Padding PKCS7.
- Permite copiar la clave generada al portapapeles.
- Descifrado mediante clave hexadecimal proporcionada por el usuario.

---

## Flujo de funcionamiento

### Cifrado

1. Seleccionar **Cifrar**.
2. Elegir archivo `.txt`.
3. Seleccionar tamaño de clave.
4. Se genera:

- clave aleatoria
- IV aleatorio

5. Se crea el archivo cifrado:

```text
archivo.txt.128.enc
archivo.txt.192.enc
archivo.txt.256.enc
```

6. Se muestra la clave para almacenarla.

---

### Descifrado

1. Seleccionar **Descifrar**.
2. Elegir archivo `.enc`.
3. Introducir la clave hexadecimal.
4. Se genera:

```text
archivo.dec.txt
```

---

## Ejecución

```bash
python AES-CBC.py
```

---

## Ejemplo de salida

Entrada:

```text
mensaje.txt
```

Salida cifrada:

```text
mensaje.txt.256.enc
```

Resultado descifrado:

```text
mensaje.dec.txt
```

---

# Vigenere.py

Implementación del **cifrado de Vigenère**, mostrando visualmente el procedimiento mediante una matriz de sustitución.

---

## Características

- Interfaz gráfica para:

  - Cifrar
  - Descifrar

- Validación de entradas:

  - Sólo letras A-Z
  - Conversión automática a mayúsculas
  - No acepta:

    - espacios
    - números
    - acentos
    - caracteres especiales

- Generación automática de la matriz de Vigenère.
- Visualización paso a paso.
- Resaltado de elementos usando colores:

  - Rojo → letra actual y posiciones analizadas
  - Verde → resultado e intersecciones

---

## Funcionamiento

### Cifrado

Para cada carácter:

1. Se obtiene la fila usando la letra del mensaje.
2. Se obtiene la columna usando la clave.
3. La intersección produce el criptograma.

Ejemplo:

Mensaje:

```text
HOLA
```

Clave:

```text
CLAVE
```

Resultado:

```text
JZLQ
```

*(depende de la clave utilizada)*

---

### Descifrado

1. Se toma la columna correspondiente a la clave.
2. Se busca la letra del criptograma.
3. Se recupera la letra original.

---

## Ejecución

```bash
python Vigenere.py
```

---

## Representación visual

Durante la ejecución se muestra:

- Mensaje / criptograma actual
- Clave utilizada
- Matriz Vigenère
- Resaltado de:

  - fila
  - columna
  - intersección
  - resultado parcial

Existe una pausa de **4 segundos** entre iteraciones para observar el proceso.

---

# Consideraciones

## AES-CBC

Archivos válidos:

Cifrado:

```text
*.txt
```

Descifrado:

```text
*.enc
```

La clave generada debe conservarse; sin ella no es posible recuperar el archivo.

---

## Vigenère

Entradas válidas:

```text
ABCDEFGHIJKLMNOPQRSTUVWXYZ
abcdefghijklmnopqrstuvwxyz
```

Entradas no válidas:

```text
Hola Mundo
ABC123
México
A_B_C
```

---

# Ejemplo de ejecución

AES:

```bash
python AES-CBC.py
```

Vigenère:

```bash
python Vigenere.py
```

---

# Algoritmos implementados

## AES-CBC

- Algoritmo: AES
- Modo: CBC
- Padding: PKCS7
- IV aleatorio de 16 bytes

---

## Vigenère

Criptografía clásica basada en sustitución polialfabética mediante tabla de desplazamientos.

---

# Licencia

Proyecto académico con fines educativos.