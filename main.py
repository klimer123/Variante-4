def pedir_dimensiones():
    while True:
        try:
            filas= int(input('Ingrese el numero de filas '))
            columnas= int(input('Ingrese el numero de columnas '))

            if filas > 0 and columnas > 0 :
                return filas, columnas
            print('Los numeros deben ser mayores a 0')
        except ValueError:
            print('ERROR, Ingrese numeros enteros')

def menu():

    filas= 0
    columnas = 0
    Matriz= None

    while True:
        print("\n===== МЕНЮ =====")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Выход")

        opcion=input('Выберите пункт: ')

        if opcion=='1':
            filas, columnas = pedir_dimensiones()
            Matriz=None
            print(f'Dimensiones guardadas {filas}x{columnas}')
        elif opcion=='2':
            print('Crear matriz')
        elif opcion=='3':
            print('Mostrar matriz')
        elif opcion=='4':
            print('Ejecutar Funciones')
        elif opcion=='5':
            print('saliendo...')
            break
        else:
            print('Ingrese un numero correcto')

menu()
