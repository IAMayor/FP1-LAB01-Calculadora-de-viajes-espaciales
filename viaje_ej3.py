edad = int(input("¿ Edad ?: "))  # en años, claro
mal_nivel=True 
while mal_nivel:
    nivel_fisico = int (input("Introduce tu nivel físico de 1 a 10: ")) # estado de forma
    if 1<=nivel_fisico<10:
        mal_nivel=False
        if edad<18:
            print("Debes ser mayor de edad")
        elif nivel_fisico<5:
            print("Debes estar en mejor forma")
        else:
            print("¡ Listo para despegar !")
    else:
        print("No es un nivel físico correcto (de 1 a 10) ")