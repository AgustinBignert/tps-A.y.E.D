#descargar libreria
import time


#and: (cond1, cond2) son True --> True
#or: (cond1, cond2) al menos una es True --> True

#Ejemplo
age=int(input("Ingrese la edad: "))
if age > 1 and age < 12:
    print("Sos menor")
elif age > 12 and age < 18:
    print("Sos adolecente")
else:
    print("Sos mayor")

#elif: Si no se cumple esta cond. evaluo esta otra.
#if, if(anidado): Si se cumple esta condicion aparte tengo que evaluar esta otra
#not = no



#Iteradores/Bucles
#Iterador: es la variable que toma cada uno de los varoles del iterable (estructura que permite que recorra sobre ella)
#For: Es el Para de pseint, conocemos de antemano cuantas veces quiero que se repita ese mensaje, secuencia de valores que ecesita una variable de iteracion.
#Funciones del for: start, stop, step 
    #start: en donde empieza la variable. Se incluye
    #stop: hasta donde termina el bucle de la variable. No se incluye
    #step: incremento de la variable, hasta que termine (stop)

i="hola mundo"

for i in range (5,16,2):
    print(i)


#for por indice: Asi es como funciona por defecto el pyhton
word_size=len(i)
for index in range (word_size):
    print(word_size[index])

#char/letra=indice 
for letra in i:
    print (letra)

#Diferencia: Sin salto de linea
for char in i:
    print (char, end="")

#char:
for char in i:
    #time.sleep: 
    time.sleep(1)
    print (char)
    
#index: indice de letras de una palabra (cada letra de una palabra ocupa un numero)
#len: longitud de palabra
#range de variable: cuenta en forma de numeros enteros la cantidad de letras pero numero por numero, linea por linea.



   

#Esto imprime la letra que ocupa en el indice una palabra
print(i[0])

#Imprime solo las posiciones de las letras de izquierda a derecha
print(i[0:8])

#Imprime solo las posiciones de las letras de derecha a izquierda de una palabra
print(i[0:-8])

print(i[0])
print(i[0:8])
print(i[0:-8])



#Whi: Mientras en pseint, 

#Los string son inmutables: no pueden ser modificados luego de ser creados, para cambiar un string debo crear uno nuevo


