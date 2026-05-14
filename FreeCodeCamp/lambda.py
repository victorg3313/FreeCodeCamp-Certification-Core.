def add_expense(expenses, amount, category):
    expenses.append({'amount': amount, 'category': category})
    
def print_expenses(expenses):
    for expense in expenses:
        print(f'Amount: {expense["amount"]}, Category: {expense["category"]}')
    
def total_expenses(expenses):
    return sum(map(lambda expense: expense['amount'], expenses))
    
def filter_expenses_by_category(expenses, category):
    return filter(lambda expense: expense['category'] == category, expenses)
    

def main():
    expenses = []
    while True:
        print('\nExpense Tracker')
        print('1. Add an expense')
        print('2. List all expenses')
        print('3. Show total expenses')
        print('4. Filter expenses by category')
        print('5. Exit')
       
        choice = input('Enter your choice: ')

        if choice == '1':
            amount = float(input('Enter amount: '))
            category = input('Enter category: ')
            add_expense(expenses, amount, category)

        elif choice == '2':
            print('\nAll Expenses:')
            print_expenses(expenses)
    
        elif choice == '3':
            print('\nTotal Expenses: ', total_expenses(expenses))
    
        elif choice == '4':
            category = input('Enter category to filter: ')
            print(f'\nExpenses for {category}:')
            expenses_from_category = filter_expenses_by_category(expenses, category)
            print_expenses(expenses_from_category)
    
        elif choice == '5':
            print('Exiting the program.')
            break



'''
# Función para añadir un gasto a la lista
def add_expense(expenses, amount, category):
    # Agrega un nuevo diccionario a la lista 'expenses' con el monto y la categoría
    expenses.append({'amount': amount, 'category': category})
    
# Función para mostrar todos los gastos en pantalla
def print_expenses(expenses):
    # Recorre cada diccionario dentro de la lista de gastos
    for expense in expenses:
        # Imprime los valores usando f-strings extrayendo las llaves 'amount' y 'category'
        print(f'Amount: {expense["amount"]}, Category: {expense["category"]}')
    
# Función para calcular el gasto total
def total_expenses(expenses):
    # Extrae solo los montos con map/lambda y los suma todos con sum()
    return sum(map(lambda expense: expense['amount'], expenses))
    
# Función para filtrar gastos según una categoría específica
def filter_expenses_by_category(expenses, category):
    # Usa filter() y una lambda para quedarse solo con los gastos que coincidan con la categoría
    return filter(lambda expense: expense['category'] == category, expenses)
    

# Función principal que controla el menú y la lógica del programa
def main():
    # Inicializa la lista de gastos vacía
    expenses = []
    
    # Bucle infinito para mantener el programa corriendo hasta que el usuario decida salir
    while True:
        # Imprime las opciones del menú con un salto de línea inicial (\n)
        print('\nExpense Tracker')
        print('1. Add an expense')
        print('2. List all expenses')
        print('3. Show total expenses')
        print('4. Filter expenses by category')
        print('5. Exit')
       
        # Captura la elección del usuario
        choice = input('Enter your choice: ')

        # Opción 1: Agregar gasto
        if choice == '1':
            # Convierte la entrada a decimal (float) para poder hacer cálculos matemáticos
            amount = float(input('Enter amount: '))
            category = input('Enter category: ')
            add_expense(expenses, amount, category)

        # Opción 2: Listar todos los gastos
        elif choice == '2':
            print('\nAll Expenses:')
            print_expenses(expenses)
    
        # Opción 3: Mostrar la suma total
        elif choice == '3':
            # Llama a total_expenses() e imprime el resultado
            print('\nTotal Expenses: ', total_expenses(expenses))
    
        # Opción 4: Filtrar por categoría
        elif choice == '4':
            category = input('Enter category to filter: ')
            print(f'\nExpenses for {category}:')
            # Guarda el objeto filtrado en una variable
            expenses_from_category = filter_expenses_by_category(expenses, category)
            # Reutiliza print_expenses para mostrar solo los resultados filtrados
            print_expenses(expenses_from_category)
    
        # Opción 5: Salir del programa
        elif choice == '5':
            print('Exiting the program.')
            # Rompe el bucle while para terminar la ejecución
            break

# Llama a la función principal para que el código empiece a ejecutarse
main()
'''