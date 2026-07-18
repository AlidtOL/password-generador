import random 
import string 
#codigo mi para funcion
###para mejorar con la reutilizacion de codigo, se puede hacer lo siguiente:
#password3 y 4 la puedo hacer en una sola funcion 
#funcion de ingresar e ingresar_num se puede hacer en una funcion
""""
def generar_placa():
    mayusculas = string.ascii_uppercase

    p1 = ""
    p2 = random.choice(mayusculas)
    num1= random.randint(100, 999)
    num2 = random.randint(100, 999)

    for i in range(3):
        p1 += random.choice(mayusculas)
    print(f"TU Placa es {p1}-{num1}-{num2} O {p2}-{num1}-{p2}")
"""
letras = string.ascii_letters 
numeros = string.digits
caracteres = string.punctuation

def generar_placa():
    letras = "".join(random.choices(string.ascii_uppercase, k=3)) #En lugar de usar un bucle for, se puede usar random.choices para generar las letras de la placa
    numero = random.randint(100, 999)
    letra = random.choice(string.ascii_uppercase)

    return f"{letras}-{numero}-{letra}"

def password1(n): 
    password = "".join(random.choices(letras+numeros+caracteres, k=n))
    return password 

def password2(n):
    if n % 2 == 0: 
        letrasp = "".join(random.choices(letras, k=n//2))
        num = "".join(random.choices(numeros+caracteres, k=n//2))
        return letrasp + numeros
    else:
        letrasp = "".join(random.choices(letras, k=n//2))
        nume = "".join(random.choices(numeros+caracteres, k=n//2 + 1))
        return letrasp + numeros
    #para definir con palabras clave y que se guarde en un archivo de texto, se puede hacer lo siguiente:
def password3(n,m):
    # m = input("ingrese palabra clave: ") 
    combinacion ="".join(random.choices(numeros+caracteres, k=n))
    return m + combinacion

def password4(n,m):
    # m = input("ingrese palabra clave: ")
    combinacion1 ="".join(random.choices(numeros+caracteres, k=n))
    combinacion2 = list(m)
    random.shuffle(combinacion2)
    combinacion_nueva= "".join(combinacion2)
    return combinacion_nueva + combinacion1
#metodo para ingresar la longitud de la contraseña
def ingresar():
    while True:
        try:
            n = int(input("Ingrese la longitud de la contraseña: "))
            if n <= 0:
                print("Por favor, ingrese un número positivo.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número entero.")
    return n
def ingresar_num():
    while True:
        try:
            n = int(input("Ingrese cantidad de caracteres especiales y numeros: "))
            if n <= 0:
                print("Por favor, ingrese un número positivo.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número entero.")
    return n

def guardar_contraseña(contra):
    servicio = input("Servicio: ")
    usuario = input("Usuario: ") 
    with open("contraseña.txt", "a" )as f:
        f.write(f"Servicio: {servicio}\n")
        f.write(f"Usuario: {usuario}\n")
        f.write(f"contraseña: {contra}\n")
        f.write("-"*40+ "\n")

while True:
    opcion = input("\nIngrese el número de la opción que desea realizar:\n1.Generar placa\n2.Generar contraseña\n3.Guardar contraseña\n4. Salir\n")

    if opcion == "1":
        placa = generar_placa()
        print(f"Placa generada: {placa}")
    elif opcion == "2":
        print("desea generar una contraseña con numeros y caracteres especiales? (s/n)")
        opcion2 = input().lower()
        if opcion2 == "s":
            n = ingresar_num()
            m = input("ingresar clave especial: ")
            contra3= password3(n,m)
            contra4= password4(n,m)
            print(f"Contraseña generada (método 1): {contra3}")
            print(f"Contraseña generada (método 2): {contra4}")
            print("\nEliga una opcion\n Desea guardar (1/2 )\nDesea salir? (s/n) " )
            opcion3 = input()
            if opcion3 == "1":
                contra = contra3
                guardar_contraseña(contra )
                print("\ncontraseña guardada en contraseña.txt")
            elif opcion3 == "2":
               contra = contra4
               guardar_contraseña(contra)
               print("\ncontraseña guardada en contraseña.txt")

            elif opcion3 == "s":
                break
            elif opcion3 == "n":
                continue
            else: 
                print("Opción inválida. Noguardar? (1/2)")

        elif opcion2 == "n":
            n = ingresar_num()
            contra1=password1(n)
            contra2=password2(n)
            print(f"Contraseña generada (método 1): {contra1}")
            print(f"Contraseña generada (método 2): {contra2}")
            print("\nEliga una opcion: \n Desea guardar (1/2 )\nDesea salir? (s/n) " )
            opcion3 = input()
            if opcion3 == "1":
                contra = contra1
                guardar_contraseña(contra)
                print("contraseña guardada en contraseña.txt")
            elif opcion3 == "2":
                contra = contra2
                guardar_contraseña(contra)
                print("Contraseña guardada en contraseña.txt")
            elif opcion3 == "s":
                break
            elif opcion3 == "n":
                continue  
            else: 
                print("Opción inválida. No se guardará ninguna contraseña.")
                
        else:
            print("Opción inválida. No se generará ninguna contraseña.")
    elif opcion == "3":
        contra = input("Ingresar contraseña manualmente: ")
        guardar_contraseña(contra)
        print("Guardado en constraseña.txt exitosamente...")

    elif opcion == "4":
        print("Saliendo del programa...")
        break
    else:
        print("Opción inválida. Por favor, seleccione una opción válida.")
    

