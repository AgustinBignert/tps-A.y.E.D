#Para ingresar un numero del 1 al 50 y mostrar del numero 1 hasta el numero indicado es asi:
number=int(input("Ingresar un numero del 1 al 50: "))
for i in range (1,number+1):
    print(i)

#Para mostrar las letras que son pares
phrase=input("ingrese una frase: ")
print("las letras pares son: ")
for i in range (0, len(phrase),2):
    print(phrase[i])

#Para mostrar las letras que son impares
phrase=input("ingrese una frase: ")
print("las letras pares son: ")
for i in range (1, len(phrase),2):
    print(phrase[i])

#Para mostrar cuantas veces entra una letra en una frase es asi
phrase=input("Ingrese una frase: ")
letter=input("Ingrese una letra: ")
counter=0

for character in phrase:
    counter+=(character==letter)
print (f"la letra {letter} aparece {counter} veces en la frase {phrase}")

#Para que el usuario cambie una frase determinadas letras por numeros es asi
    #En este caso, cambio la a por 4 y e por 3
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

#Se usa para que controle que el usuario ingrese digitos del 0 al 9
str.isdigit()

#Para que transforme digitos de un numeros a letras (1=uno, 9=nueve)es asi:
number=input("ingrese un numero de un solo digito: ")
if len(number)==1 and number .isdigit:
        number=int(number)
        numbers=[0,1,2,3,4,5,6,7,8,9]
        letters=["uno","dos","tres","cuatro","cinco","seis","siete","ocho","nueve"]
        for i in range (len(numbers)):
                if number == numbers[i]:
                    print (f"el numero {number} en letras es {number[:]}")
                else:
                     print("error, el numero que ingresaste tiene mas de un digito")

#Para mostrar una palabra a la vez if que te imprima cada palabra en una linea estilo lista, sin usar listas
    #Significa que va usar ["hola", "mundo"]
phrase = input("Ingrese una frase: ")
word = ""

for character in phrase:
    if character != " ":        # Mientras no sea espacio…
        word += character        # …añade el carácter a word
    else:
        print(word)              # Al encontrar espacio, imprime la palabra
        word = ""                # y reinicia word para la siguiente

# Al salir del bucle, puede quedar la última palabra en word
if word:
    print(word)


# para seleccionar un valor de una lista dentro de otra lista 
lista= [1,3,4,[66,77,88]]
print(lista[3][1])

#Ciclo while
character=0
while counter <5:
     counter+=1
     #Esto hace que sume uno al contador que inicia en 0.
print(counter)

#Si agrego abajo del counter un if elimina un numero o algo que le diga
character=0
while counter <5: 
    if counter ==3:
        continue #Esta vuelve al bucle de while
print (counter)

#Para crear un menu donde el usuario interactue es asi
while True:
    print("Opcion 1")
    print("Opcion 2")
    print("Opcion 3")
    option=int(input("Ingrese la opcion"))

    if option==1:
        print("Elegiste la opcion uno")
    elif option==2:
         print("Elegiste la opcion dos")
    elif option==3:
         print("Elegiste la opcion tres")
         break #Esto rompe el iterador/bucle
    else:
         print("Elegiste una opcion no valida")

#Estructuras de datos simples (para almacenar mas de un dato en una variable)
#listas
my_list=[1,2,5, "texto", True[2,4]]
print(my_list) #Esto te muestra la variable
print(my_list[3]) #Aca te muestra la posicion 3 de la lista
#Si arriba en ves de poner [3], pongo [2,5] te muestra desde la posicion 2 a 5

#Para cambiar el tipo de dato en una lista es asi:
my_list=[1,2,5, "texto", True[2,4]]
print(my_list)
new_list=my_list
new_list[3]="Nuevo texto" # El [] selecciona la posicion a cambiar
print(new_list)

#Para que te aparesca la lista en forma lineal por arriba es asi:
my_list=[1,2,5, "texto", True[2,4]]
for index in range(len(my_list)):
     print (my_list[index])

#Para agregar elementos al final de la lista
my_list=[1,2,5, "texto", True[2,4]]
my_list.append (False) #Este es el comando que agrega, adentro del parentesis, elegir que agregar
# .insert(): Te inserta a la lista la que le quieras agregar despues del uno
# .pop(): Elimina la posicion que uno quiera de una lista