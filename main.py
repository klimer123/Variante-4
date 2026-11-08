def menu():
    while True:
        print("\n===== МЕНЮ =====")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Выход")

        opcion=input('Выберите пункт: ')

        if opcion=='1':
            print('Ingrese las dimensiones de la matriz')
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
