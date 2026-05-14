def verify_card_number(card_number):
    sum_of_odd_digits = 0
    card_number_reversed = card_number[::-1]
    odd_digits = card_number_reversed[::2]

    for digit in odd_digits:
        sum_of_odd_digits += int(digit)

    sum_of_even_digits = 0
    even_digits = card_number_reversed[1::2]
    for digit in even_digits:
        number = int(digit) * 2
        if number >= 10:
            number = (number // 10) + (number % 10)
        sum_of_even_digits += number
    total = sum_of_odd_digits + sum_of_even_digits
    print(total)
    return total % 10 == 0

def main():
    card_number = '4111-1111-4555-1141'
    card_translation = str.maketrans({'-': '', ' ': ''})
    translated_card_number = card_number.translate(card_translation)

    if verify_card_number(translated_card_number):
        print('VALID!')
    else:
        print('INVALID!')

main()

'''
# Función que aplica el algoritmo de Luhn para validar la tarjeta
def verify_card_number(card_number):
    sum_of_odd_digits = 0
    
    # PASO 1: Invertimos el número de la tarjeta (de atrás hacia adelante)
    # Ejemplo: '1234' se convierte en '4321'
    card_number_reversed = card_number[::-1]
    
    # PASO 2: Tomamos los dígitos en posiciones impares (1ro, 3ro, 5to...)
    # El [::2] salta de 2 en 2 empezando desde el índice 0
    odd_digits = card_number_reversed[::2]

    # Sumamos todos esos dígitos impares
    for digit in odd_digits:
        sum_of_odd_digits += int(digit)

    sum_of_even_digits = 0
    
    # PASO 3: Tomamos los dígitos en posiciones pares (2do, 4to, 6to...)
    # El [1::2] empieza en el índice 1 y salta de 2 en 2
    even_digits = card_number_reversed[1::2]
    
    for digit in even_digits:
        # Multiplicamos el dígito par por 2
        number = int(digit) * 2
        
        # Si el resultado es de dos dígitos (ej: 12), sumamos sus cifras (1+2=3)
        if number >= 10:
            # // 10 saca la decena, % 10 saca la unidad
            number = (number // 10) + (number % 10)
        
        # Acumulamos el resultado en la suma de pares
        sum_of_even_digits += number
        
    # PASO 4: Sumamos los resultados de impares y pares procesados
    total = sum_of_odd_digits + sum_of_even_digits
    
    print(total) # Imprimimos el total para ver el cálculo
    
    # PASO 5: Si el total es divisible entre 10, la tarjeta es válida
    return total % 10 == 0

# Función principal del programa
def main():
    # Número de tarjeta de prueba (con guiones)
    card_number = '4111-1111-4555-1141'
    
    # Creamos una "tabla de traducción" para limpiar el número
    # Esto dice: "si ves un '-' o un ' ', cámbialo por nada (quitarlo)"
    card_translation = str.maketrans({'-': '', ' ': ''})
    
    # Aplicamos la limpieza al número original
    translated_card_number = card_number.translate(card_translation)

    # Llamamos a la función de verificación y mostramos el resultado
    if verify_card_number(translated_card_number):
        print('VALID!')
    else:
        print('INVALID!')

# Ejecutamos el programa
main()
'''