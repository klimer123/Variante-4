import random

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

def crear_manual(filas,columnas):
    matriz= []
    for i in range(filas):
        fila=[]
        for j in range(columnas):
            numero=int(input(f'Elemento en la posicion [{i}]x[{j}]: '))
            fila.append(numero)
        matriz.append(fila)
    return matriz

def crear_automatico(filas,columnas):
    matriz= []
    for i in range(filas):
        fila=[]
        for j in range(columnas):
            numero= random.randint(0,100)
            fila.append(numero)
        matriz.append(fila)
    return matriz

def mostrar_matriz(matriz):
    print("\n=== СОЗДАННЫЙ МАССИВ ===")

    for fila in matriz:
        for numero in fila:
            print(numero, end="\t")
            
        print()

def funcion_1(matriz):
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j]<10:
                matriz[i][j]=42

def funcion_2(matriz):
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            matriz[i][j] = matriz[i][j] ** 2


def funcion_6(matriz):
    print("\nSuma de las filas:")

    for i in range(len(matriz)):
        suma_fila = 0

        for j in range(len(matriz[i])):
            suma_fila += matriz[i][j]

        print(f"Fila {i + 1}: {suma_fila}")

    print("\nSuma de las columnas:")

    for j in range(len(matriz[0])):
        suma_columna = 0

        for i in range(len(matriz)):
            suma_columna += matriz[i][j]

        print(f"Columna {j + 1}: {suma_columna}")

def funcion_16(matriz):
    encontrada = False

    for i in range(len(matriz)):
        if 10 in matriz[i]:
            print(f"Строка {i + 1}")
            encontrada = True

    if not encontrada:
        print("Строки с числом 10 не найдены")


def funcion_24(matriz):
    maximo = matriz[0][0]
    fila_max = 0
    columna_max = 0

    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] > maximo:
                maximo = matriz[i][j]
                fila_max = i
                columna_max = j

    print("Максимальный элемент:", maximo)
    print("Номер строки:", fila_max + 1)
    print("Номер столбца:", columna_max + 1)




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
            if filas == 0 or columnas == 0:
                print('primero debes debes darle dimensiones a la matriz')
            else:
                while True:
                    print("\n=== СОЗДАНИЕ МАССИВА ===")
                    print("1. Вручную")
                    print("2. Автоматически")
                    print("0. Назад")
                    tipo=input("Выберите пункт: ")
                    if tipo== '1':
                        Matriz=crear_manual(filas,columnas)
                        print('Matriz creada correctamente')
                        
                        for filas in Matriz:
                            print(filas) 

                    elif tipo== '2':
                        Matriz=crear_automatico(filas,columnas)
                        print('Matriz creada correctamente')
                                                
                        for filas in Matriz:
                            print(filas) 

                    elif tipo == '0':
                        print('cerrando programa...')
                        break
                    else:
                        print('Opccion Incorrecta')

        elif opcion=='3':
            if Matriz is None:
                print('Primero debes de crear una matriz')
            else:
                mostrar_matriz(Matriz)

        elif opcion=='4':
            if Matriz==None:
                print('Debes de crear primero una matriz')
            else:
                 while True:
                    print("\n=== ВЫПОЛНЕНИЕ ФУНКЦИЙ ===")
                    print("a. Функция 1")
                    print("b. Функция 2")
                    print("c. Функция 6")
                    print("d. Функция 16")
                    print("e. Функция 24")
                    print("0. Назад")

                    funcion = input("Выберите функцию: ")
                    if funcion == "a":
                        funcion_1(Matriz)
                        print("Resultado:")
                        mostrar_matriz(Matriz)
                    elif funcion == "b":
                        funcion_2(Matriz)
                        print("Resultado:")
                        mostrar_matriz(Matriz)
                    elif funcion == "c":
                        funcion_6(Matriz)
                    elif funcion == "d":
                        funcion_16(Matriz)

                    elif funcion == "0":
                        break
                    elif funcion == "e":
                        funcion_24(Matriz)

                    else:
                        print("Opcion incorrecta")
                    funcion = input("Выберите функцию: ")

        elif opcion=='5':
            print('saliendo...')
            break

        else:
            print('Ingrese un numero correcto')

menu()
