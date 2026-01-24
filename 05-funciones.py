def funcion1():
    print("Hola Mundo")

def funcion2(a,b):
    suma=a+b
    print("la suma de {} +{} ={}".format(a,b,suma))

def funcion3(a,b):
    return a+b

def main():
    funcion1()
    funcion2(5,3)
    print(funcion3(5,3))

if __name__ == "__main__":
    main()
