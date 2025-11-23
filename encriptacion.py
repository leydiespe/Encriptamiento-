from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import base64
import os 

def encode (key, text):
    cipher = AES.new (key, AES.MODE_CBC)
    text_bytes = cipher.encrypt(pad(text.encode(),AES.block_size))
    vi = base64.b64encode(cipher.iv).decode('utf-8')
    text_encrypted =base64.b64encode(text_bytes).decode('utf-8')
    return vi, text_encrypted

def decode(key, iv, text):
    iv = base64.b64decode(iv)
    text = base64.b64decode(text)
    cipher = AES.new (key, AES.MODE_CBC, iv)
    pt = unpad(cipher.decrypt(text),AES.block_size)
    return pt.decode('utf-8')

ruta = r"C:\Users\leydi\OneDrive\Documentos\Uni Salesiana\2.Semestre"

mensaje_archivo = os.path.join(ruta, "mensaje.txt")
resultado_archivo = os.path.join(ruta, "resultado.txt")

while True:
    print("\n==============================")
    print("      MENÚ DE OPCIONES")
    print("==============================")
    print("1. Encriptar mensaje")
    print("2. Desencriptar mensaje")
    print("3. Salir")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        try:
            with open(mensaje_archivo, "r", encoding="utf-8") as f:
                mensaje = f.read()

            key = get_random_bytes(32)  # AES-256
            iv, texto_encriptado = encode(key, mensaje)

            # Guardar en archivo
            with open(resultado_archivo, "w", encoding="utf-8") as f:
                f.write(base64.b64encode(key).decode('utf-8') + "\n")
                f.write(iv + "\n")
                f.write(texto_encriptado + "\n")

            print("\nMensaje encriptado con éxito.")
            

        except FileNotFoundError:
            print("\n❌ ERROR: No se encontró mensaje.txt")
            print("Debes crear este archivo con tu mensaje.")

    elif opcion == "2":
        try:
            with open(resultado_archivo, "r", encoding="utf-8") as f:
                key_b64 = f.readline().strip()
                iv = f.readline().strip()
                texto_encriptado = f.readline().strip()

            key = base64.b64decode(key_b64)

            texto_descifrado = decode(key, iv, texto_encriptado)

            print("\n=================================")
            print("    TEXTO DESENCRIPTADO")
            print("=================================")
            print(texto_descifrado)

        except FileNotFoundError:
            print("\n❌ ERROR: No se encontró resultado.txt")
            print("Primero debes encriptar un mensaje (opción 1).")

        except Exception as e:
            print("\n❌ ERROR al desencriptar:", str(e))

    elif opcion == "3":
        print("\nPrograma finalizado.")
        break

    else:
        print("\nOpción no válida. Intente de nuevo.")