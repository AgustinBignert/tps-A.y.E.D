#Alumno: Bignert Nicolás Agustín
#Comision: 5


#Ejercicio 1 
    #Ejecuto programa
print("Hola mundo")

#Ejercicio 2 
    #Defino variable
message="Hola mundo"

    #Ejecuto programa
print(message)

#Ejercicio 3
    #Defino variable
number_1=4

    #Ejecuto programa
print(number_1)


#Ejercicio 4
    #Defino variable
number_1=4.5

    #Ejecuto Programa
print(number_1)


#Ejercicio 5
    #Defino variable
name="Agus"

    #Ejecuto programa
print("Welcome", name)


#Ejercicio 6
    #Defino variable
number_1= 3
number_2= 5

    #Ejecuto programa
print(f"Mostrar primer numero: {number_2}, Mostrar segundo numero: {number_1}")


#Ejercicio 7
    #Defino constante
number_1=int(input("Ingrese un numero: "))

    #Ejecuto programa
print ("Has introducido el numero:",number_1, "Gracias" )


#Ejercicio 8
    #Defino variable
number_1=int(input("Ingrese el primer numero: "))
number_2=int(input("Ingrese el segundo numero: "))
result_1 = number_1 + number_2
result_2= number_1 - number_2
result_3= number_1 * number_2
result_4= number_1 / number_2

    #Ejecuto programa
print (f"El resultado de la suma de los numeros es: {result_1}")
print (f"El resultado de la resta de los numeros es: {result_2}")
print (f"El resultado de la multiplicacion de los numeros es: {result_3}")
print (f"El resultado de la divicion de los numeros es: {result_4}")


#Ejercicio 9:
    #Defino Variables
a = int(input("Ingrese el primer el valor de a: "))
b = int(input("Ingrese el valor de b: "))
x = int(input("Ingrese el valor de x: "))
y = int(input("Ingrese el valor de y: "))
n = int(input("Ingrese el valor de n: "))

result_1 = 5*a + 10*b
result_2 = b*b
result_3 = 2*x-y
result_4 = (2*n-1)/(2*n-1)

    #Ejecuto Programa
print(f"El resultado de la cuenta uno (5*a + 10*b) es de: {result_1} ")
print(f"El resultado de la cuenta uno (b*b) es de: {result_2}")
print(f"El resultado de la cuenta uno (2*x-y) es de: {result_3} ")
print(f"El resultado de la cuenta uno (2*n-1)/(2*n-1) es de: {result_4}")


#Ejercicio 10
    #Defino Variables
number_1=float(input("Ingrese un numero en decimal: "))
number_2=int(input("Ingrese un numero entero: "))

suma=number_1 + number_2
    #Ejecuto programa
print(f"El resultado de la suma es: {suma} ")


#Ejercicio 11
    #Defino variables
a=int(input("Ingrese el valor de a: "))
b=int(input("Ingrese el valor de b: "))  

    #Ejecuto programa
if a == b :
    print("Numeros iguales")


#Ejercicio 12
    #Definir variables
a=int(input("Ingrese el valor de a: "))
b=int(input("Ingrese el valor de b: "))

    #Ejecuto programa
if a>b :
    print(f"{a} es mayor que {b}")
else:
    print(f"{b} es mayor que {a}")


#Ejercicio 13
    #Definir variables
a=(input("Ingrese una palabra: "))
numeros_de_caracteres=len(a)

    #Ejecuto programa
if numeros_de_caracteres>5:
    print(numeros_de_caracteres)


#Ejercicio 14
    #Definir variables
a=int(input("Ingrese el valor de a: "))
b=int(input("Ingrese el valor de b: "))

    #Ejecuto programa
if a>b :
    print(f"{a} es mayor que {b}")
elif b>a:
    print(f"{b} es mayor que {a}")
else:
    print(f"{a} y {b}, son numeros iguales") 


#Ejercicio 15
    #Definir variables
a = (input("Ingrese el valor de a: "))
b = (input("Ingrese el valor de b: "))
number_of_characters_a = len(a)
number_of_characters_b = len(b)

    #Ejecuto programa
if number_of_characters_a>number_of_characters_b:
    print(f"{a} tiene {number_of_characters_a} y tiene mas caracteres que {b} con sus {number_of_characters_b} caracteres")
elif number_of_characters_b>number_of_characters_a:
    print(f"{b} tiene {number_of_characters_b} y tiene mas caracteres que {a} con sus {number_of_characters_a} caracteres")
else:
    print(f"{a} tiene {number_of_characters_a} y tiene la misma cantidad de caracteres que {b} con sus {number_of_characters_b} caracteres")


#Ejercicio 16
    #Definir variables
a = int(input("Ingrese el valor de a: "))

    #Ejecuto programa
if a>0:
    print(f"{a} es un numero positivo")
elif a<0:
    print(f"{a} es un numero negativo")

#Ejercicio 17
    #Definir variables
a = int(input("Ingrese el valor de a: "))
b = int(input("Ingrese el valor de b: "))
c = int(input("Ingrese el valor de c: "))
lista_en_orden = a,b,c

    #Ejecuto programa
print(lista_en_orden)


#Ejercicio 18
    #Definir variables
a = int(input("Ingrese el valor de a: "))
b = int(input("Ingrese el valor de b: "))
divicion=a/b

    #Ejecuto programa
if b==0:
    print("Error")
elif b!=0 :
    print(divicion)

