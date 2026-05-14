text = 'mrttaqrhknsw ih puggrur'
custom_key = 'happycoding'

def vigenere(message, key, direction=1):
    key_index = 0
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    final_message = ''

    for char in message.lower():

        # Append any non-letter character to the message
        if not char.isalpha():
            final_message += char
        else:        
            # Find the right key character to encode/decode
            key_char = key[key_index % len(key)]
            key_index += 1

            # Define the offset and the encrypted/decrypted letter
            offset = alphabet.index(key_char)
            index = alphabet.find(char)
            new_index = (index + offset*direction) % len(alphabet)
            final_message += alphabet[new_index]
    
    return final_message

def encrypt(message, key):
    return vigenere(message, key)
    
def decrypt(message, key):
    return vigenere(message, key, -1)

print(f'\nEncrypted text: {text}')
print(f'Key: {custom_key}')
decryption = decrypt(text, custom_key)
print(f'\nDecrypted text: {decryption}\n')



'''
PROYECTO: CIFRADO DE VIGENÈRE
Descripción: Este script permite cifrar y descifrar mensajes usando una palabra clave.
La lógica se basa en desplazar cada letra del mensaje según la posición de 
la letra correspondiente en la clave.


# 1. Configuración inicial
text = 'mrttaqrhknsw ih puggrur'
custom_key = 'happycoding'

def vigenere(message, key, direction=1):
    
    Función principal que procesa el mensaje.
    direction = 1  -> Cifra el mensaje (suma posiciones)
    direction = -1 -> Descifra el mensaje (resta posiciones)
    
    key_index = 0
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    final_message = ''

    # Recorremos el mensaje letra por letra en minúsculas
    for char in message.lower():

        # PASO A: Si no es una letra (espacios, puntos, etc.), se queda igual
        if not char.isalpha():
            final_message += char
        else:        
            # PASO B: Determinar qué letra de la clave vamos a usar
            # El operador % (módulo) permite que la clave se repita si es más corta que el mensaje
            key_char = key[key_index % len(key)]
            key_index += 1

            # PASO C: Calcular el movimiento (offset)
            # Buscamos la posición de la letra de la clave en el alfabeto (ej: 'a'=0, 'b'=1)
            offset = alphabet.index(key_char)
            
            # Buscamos la posición de la letra actual del mensaje
            index = alphabet.find(char)
            
            # PASO D: Aplicar la fórmula matemática
            # (Posición original + (desplazamiento * dirección)) % 26
            # El % 26 asegura que si pasamos de la 'z', regresemos a la 'a'
            new_index = (index + offset * direction) % len(alphabet)
            
            # Agregamos la nueva letra al mensaje final
            final_message += alphabet[new_index]
    
    return final_message

def encrypt(message, key):
    Atajo para cifrar llamando a vigenere con dirección positiva
    return vigenere(message, key)
    
def decrypt(message, key):
    Atajo para descifrar llamando a vigenere con dirección negativa
    return vigenere(message, key, -1)

# 2. Ejecución y Resultados
# Imprimimos los datos iniciales usando f-strings y saltos de línea (\n)
print(f'\n--- PROCESANDO MENSAJE ---')
print(f'Texto original/cifrado: {text}')
print(f'Clave utilizada: {custom_key}')

# Llamamos a la función de descifrado
decryption = decrypt(text, custom_key)

# Mostramos el resultado final
print(f'\nResultado (Descifrado): {decryption}\n')
'''