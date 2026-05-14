def convert_to_snake_case(pascal_or_camel_cased_string):

    snake_cased_char_list = [
        '_' + char.lower() if char.isupper()
        else char
        for char in pascal_or_camel_cased_string
    ]

    return ''.join(snake_cased_char_list).strip('_')

def main():
    print(convert_to_snake_case('IAmAPascalCasedString'))

    

main()

'''
def convert_to_snake_case(pascal_or_camel_cased_string):
    # Creamos una nueva lista usando "List Comprehension"
    snake_cased_char_list = [
        # Si la letra es mayúscula, le ponemos un '_' y la pasamos a minúscula
        '_' + char.lower() if char.isupper()
        # Si no es mayúscula (es minúscula o número), la dejamos igual
        else char
        # Iteramos por cada carácter de la cadena original
        for char in pascal_or_camel_cased_string
    ]

    # Unimos la lista en un solo string y quitamos el '_' del inicio si existe
    return ''.join(snake_cased_char_list).strip('_')

def main():
    # Probamos la función con una cadena en PascalCase
    print(convert_to_snake_case('IAmAPascalCasedString'))

# Ejecutamos la función principal
main()

'''