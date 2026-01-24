'''
Operación de multiplicación de a x b utilizando sumas
a=3
b=4
salida: 3+3+3+3=12
'''

def multiplicar_con_sumas(a, b):
    resultado = 0
    operacion_str = ""
    for i in range(b):
        resultado += a
        operacion_str += str(a)
        if i < b - 1:
            operacion_str += "+"
    return resultado, operacion_str

def main():
    a = 9
    b = 8
    print(f"Operación de multiplicación de {a} x {b} utilizando sumas")
    resultado, operacion_str = multiplicar_con_sumas(a, b)
    print(f"salida: {operacion_str}={resultado}")

if __name__ == "__main__":
    main()
