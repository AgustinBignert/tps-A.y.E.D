#Ejercicio 1
    #Definir variables
text="mordor"
#Ejecutar programa
print (text[0])
print (text[2])

#Ejercicio 2 
    #Definir variable
word=input("Ingrese una palabra: ")
    #Ejecutar programa
print(word[0].capitalize())

#Ejercicio 3
    #Definir variable
phrase=input("Ingrese una frase: ")
size_phrase=len(phrase)
    #Ejecutar programa
if size_phrase>5:
    print(phrase[0:3])

#Ejercicio 4
    #Definir variable
number=int(input("Ingrese un numero del mayor que 1 y menor que 50: "))
for number in range (1,number):
    #Ejecutar programa
    print(number)

#Ejercicio 5
    #Definir variable
word_1=input("Ingrese su primer palabra: ")
word_2=input("Ingrese su segunda palabra: ")
    #Ejecuto programa
    #Concatenacion 1
print("%s%s" %(word_1, word_2))
    #Concatenacion 2
print(f"{word_1}{word_2}")
    #Concatenacion 3
print("{}{}".format(word_1, word_2))

#Ejercicio 6
    #Definir variable
name=input("Ingrese nombre: ")
last_name=input("Ingrese apellido: ")
characters_name=len(name)
characters_last_name=len(last_name)


    #Ejecuto programa
print(name.capitalize())
print(last_name.capitalize())

#Ejercicio 7
    #Definir variable
phrase=input("Ingrese una frase: ")

    #Ejecuto programa
print(phrase[:10:2])

#Ejercicio 8
    #Definir variable
phrase=input("Ingrese una frase: ")
letter=input("Ingrese una letra: ")
characters=len(letter)
contador=0


for characters in phrase:
    if characters == letter:
        contador += 1
print(f"La letra {letter} aparece {contador} veces")

#Ejercicio 9
phrase=input("ingrese una frase: ")
new_phrase=""

for character in phrase:
    if character=="a":
        new_phrase+="4"
    elif character=="e":
        new_phrase+="3"
    else:
        new_phrase+=character
print(f"la frase modificada quedaria asi {new_phrase}")

#Ejercicio 10
file_name = input("Ingrese un nombre de un archivo: ")
new_file = ""
en_ext = False        # ← flag que indica si ya pasamos el punto

for ch in file_name:
    if ch == ".":    
        en_ext = True  # a partir de ahora, estamos en la extensión
        continue       # opcional: no copiamos el punto al resultado
    if en_ext:
        new_file += "#"        # reemplazamos TODO en la extensión por '#'
    elif ch == " ":
        new_file += "_"        # seguimos reemplazando espacios por '_'
    else:
        new_file += ch         # copiamos caracteres de la raíz

print(new_file)

#Ejercicio 11
number = input("Ingresa un número de un solo dígito: ")

# 1) Validar longitud y que sea dígito
if len(number) == 1 and number.isdigit():
    n = int(number)
    
    # 2) Lista de nombres (índice 0 → "cero", 1 → "uno", …, 9 → "nueve")
    letras = [
        "cero", "uno", "dos", "tres", "cuatro",
        "cinco", "seis", "siete", "ocho", "nueve"
    ]
    
    # 3) Mostrar resultado usando indexación directa
    print(f"El número {n} en letras es «{letras[n]}»")
else:
    print("Error: debes ingresar un solo dígito del 0 al 9.")


#Ejercicio 12
phrase=input("Ingrese una frase: ")

for i in phrase:
    if i == ".":
        break
    else:
        print(i)


#Ejercicio 13
list=[2,65,34,3,8,65]

pos0=0
pos2=2
pos5=5

print (list[pos0]+list[pos2]+list[pos5])

#Ejercicio 14
cake = ["Chocolate", "Huevos", "Manteca", "Crema de leche", "Frutillas"]

for i in cake:
    if i=="Frutillas":
        cake.append("Canela en polvo")
        print (i)
    
    else:
        print (i)


#Ejercicio 15
list=[56,7,34,19,3,1,76,2,81,4,2,8]
long_list=len(list)

for i in range (0, long_list, 2):
    print(list[i])


#Ejercicio 16
list1= ["Amarillo", "Azul" , "Violeta"]
list2=["Zapallo", "Tomate", "Limon"]

addition=list1+list2

print(addition)

#Ejercicio 17
movie=[]
number=int(input("Ingrese un numero del 1 al 10: "))

if 1<=number<=10:
    for i in range(number):
        n=input("Ingrese nombre de pelicula: ")
        movie.append(n)
        print (n)
else:
    print("El numero ingresado no esta en el rango de 1 a 10")

#Ejercicio 18
fruits=["Manzana","Pera", "Banana"]
vegetables=["Brocoli", "Apio", "Zapallitos"]

print(fruits[0], vegetables[0], fruits[1], vegetables[1], fruits[2], vegetables[2])

#Ejercicio 19
names=["Agustin", "Nicolas", "Bignert", "Carricondo"]
name_entered=input("Ingrese un nombre: ")
found=False

for i in names:
    if i == name_entered:
        found=True
        break
if found:
    print("El nombre ingresado existe en lista")
else:
    print("El nombre ingresado no existe en la lista")

#Ejercicio 20
phrase = input("Ingrese una frase: ")
new_list = phrase.split()  # divide la frase en palabras por espacios

print(new_list)

#Ejercicio 21
phrase=input("Ingrese una frase: ")
new_list=[]

for i in phrase:
    if i==i:
        new_list.append(i)

print(new_list)

#Ejercicio 22
#Defino Variables
list_names=[]
list_surnames=[]

#Declaro variables
numb=int(input("Ingrese el numero de nombres completos: "))
full_names=[]

for i in range (numb):
    names=input("Ingrese la cantidad de nombres: ")
    full_names.append(names)

#Ejecucion
for names in full_names:
    changing_variable=True
    name= ""
    surname= ""

    for letters in names:
        if letters==" ": 
            changing_variable=False
        if changing_variable==False and letters!=" ":
            surname+=letters
        if changing_variable:
            name+=letters
    list_names.append(name)
    list_surnames.append(surname)
   
print (list_names)
print (list_surnames)

#Ejercicio 23
for i in range(8):
    while True:
        try:
            numero = int(input("Ingresá un número entre 1 y 10: "))
            if 1 <= numero <= 10:
                break  # El número está dentro del rango, salimos del bucle
            else:
                print("El número no está entre 1 y 10. Intentá de nuevo.")
        except ValueError:
            print("Eso no es un número válido. Intentá de nuevo.")

    print(f"Número válido ingresado: {numero}")

#Ejercicio 24
#Forma uno
phrase=input("Ingrese una frase: ")
list=[]
p=phrase.split()
list+=p
print (list)

#Forma dos
phrase=input("Ingrese una frase: ")
counter=""
for i in phrase:
    counter+=i
print(counter)

# Ejercicio 25
number=int(input("Ingrese la cantidad de numeros que desee que tenga su lista: "))
list=[]
list_digits=[]

for i in range(number):
    x=str(input("Ingrese un numero que desee: "))
    list.append(x)

for number in list:
    digits=0
    for digit in number:
        digits+=1  
    list_digits.append(digits)
print (f"La cantidad de digitos de los numeros ingresados es: {list_digits}")

# Ejercicio 27
import random
counter=0

for tiradas in range (20): 
    x=random.randint(1,6) 
    counter+=x
    print (x)

average=counter/20
print (f"El promedio de las 20 tiradas es de {average}")

# Ejercicio 29
x=int(input("Ingrese la cantidad de notas que desee: "))
list_notes=[]

for i in range(x):
    note=int(input("Ingrese una nota: "))
    list_notes.append(note)
    
print (list_notes)

# Ejercicio 34
import random
list_numbers=[]

for i in range (10):
    number=random.randint(0,10)
    list_numbers.append(number)

print(list_numbers)

largest_number=0
smaller_number=10

for number in list_numbers:
    if number>largest_number:
        largest_number=number

    if number<=smaller_number :
        smaller_number=number
        
print (f"El numero mayor es: {largest_number}")  
print (f"El numero menor es: {smaller_number}")  

# Ejercicio 36
import random
x=int(input("Ingrese un numero positivo: "))
y=int(input("Ingrese un numero positivo: "))

if x>y:
    print(f"El numero {x} es mayor que el numero {y}, intentelo nuevamente")

number_ramdom=random.randint(x,y)

print (number_ramdom)
acierto=int(input("Ingrese el numero que cree que la maquina haya elegido: "))

if number_ramdom==acierto:
    print("El numero ingresado es igual al numero que eligio la maquina. Adivinaste!")

else:
    print("El numero ingresado no es igual al numero que eligio la maquina. No adivinaste!")
