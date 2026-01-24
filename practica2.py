'''
Docstring para practica2
Crear un programa que tenga un menu con las siguientes opciones:
1.⁠ ⁠suma
2.⁠ ⁠resta
3.⁠ ⁠multiplicacion
4.⁠ ⁠division
5.⁠ ⁠salir

Cada opcio debe ser una funcion diferente
Debe de limpiar la pantalla al inicio, pausa para mostrar el resultado y limpiar de nuevo
'''
import os

def limpiar_pantalla():
    # Detecta el sistema operativo para usar el comando adecuado
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def pausar():
    input("\nPresione Enter para continuar...")

def pedir_numeros():
    try:
        a = float(input("Ingrese el primer número: "))
        b = float(input("Ingrese el segundo número: "))
        return a, b
    except ValueError:
        print("Error: Debe ingresar valores numéricos.")
        return None, None

def suma():
    print("--- SUMA ---")
    a, b = pedir_numeros()
    if a is not None:
        print(f"Resultado: {a} + {b} = {a + b}")

def resta():
    print("--- RESTA ---")
    a, b = pedir_numeros()
    if a is not None:
        print(f"Resultado: {a} - {b} = {a - b}")

def multiplicacion():
    print("--- MULTIPLICACIÓN ---")
    a, b = pedir_numeros()
    if a is not None:
        print(f"Resultado: {a} * {b} = {a * b}")

def division():
    print("--- DIVISIÓN ---")
    a, b = pedir_numeros()
    if a is not None:
        if b != 0:
            print(f"Resultado: {a} / {b} = {a / b}")
        else:
            print("Error: No se puede dividir entre cero.")

def main():
    while True:
        limpiar_pantalla()
        print("MENÚ DE OPERACIONES")
        print("1. Suma")
        print("2. Resta")
        print("3. Multiplicación")
        print("4. División")
        print("5. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == '1':
            suma()
            pausar()
        elif opcion == '2':
            resta()
            pausar()
        elif opcion == '3':
            multiplicacion()
            pausar()
        elif opcion == '4':
            division()
            pausar()
        elif opcion == '5':
            print("Saliendo del programa...")
            break
        else:
            print("Opción no 2válida.")
            pausar()

if __name__ == "__main__":
    main()
