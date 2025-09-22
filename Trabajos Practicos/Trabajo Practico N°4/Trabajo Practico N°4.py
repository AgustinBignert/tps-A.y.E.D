# #Ejercicio 1
array=[1,2,3,4,5]

print (array)


# #Ejercicio 2
array=[1,2,3,4,5]

print (array[::-1])


# #Ejecicio 3
import random

#Vector con numeros aleatorios del 1 al 30
array=[random.randint(5,30) for i in range(20)]

# Imprimo array
print (array)


#Numero a verificar en vector 
x=int(input("Ingrese el valor que desee verificar en el vector: "))

# Cumple la funcion de contar posiciones de array
Accumulator=0

# recorre todas las posiciones del array
for i in array:
    #Por cada posicion se suma 1 del array
    Accumulator=Accumulator+1
    if i==x:
        print ("Este valor si pertenece al vector")
        break
    if Accumulator==20 and i!=x:
        print ("Este valor no pertenece al  vector")


# #Ejercicio 4
array=[]

for i in range (3):
    names=input("Ingrese un nombre que desee: ")
    array.append(names)
   
print("zzz")
print (array)


# #Ejercicio 5
import random

#Vector con numeros aleatorios del 1 al 20
array=[random.randint(1,20) for i in range(20)]

print (array)
position_array1=int(input("Ingrese la posicion (del 1 al 20) inicial que desee saber del vector: "))
position_array2=int(input("Ingrese la posicion (del 1 al 20) final que desee saber del vector: "))

print(array[position_array1:position_array2])


# #Ejercicio 6
import random

#Vector con 30 valores con numeros aleatorios del 1 al 100
array=[random.randint(1,100) for i in range(30)]
print (array)

p1=int(input("Ingrese el valor de posicion (del 1 al 30) del vector: "))
p2=int(input("Ingrese el valor de posicion (del 1 al 30) del vector: "))


array[p1],array[p2]= array[p2],array[p1]
print(array)


# #Ejercicio 7
import random

#Vector con 18 valores con numeros aleatorios del 1 al 50
array=[random.randint(1,50) for i in range(18)]
print (array)

suma_total=0

#Recorrer elementos de vector
for elements in array:
    suma_total+=elements
print (suma_total)


# #Ejercicio 8
import random

#Vector con 18 valores con numeros aleatorios del 1 al 50
array=[random.randint(1,50) for i in range(18)]
print (array)

suma_total=0

#Recorrer elementos de vector
for elements in array:
    suma_total+=elements
    
average=suma_total/50
print (average)


# #Ejercicio 9
import random

#Vector con 18 valores con numeros aleatorios del 1 al 50
array=[random.randint(1,50) for i in range(18)]
print (array)

print (f" El valor maximo del vector es: {max(array)}")        
print (f" El valor minimos del vector es: {min(array)}")


# #Ejercicio 10
array=[True,False,True]

for i in array:
    if i==True:
        print("Esta butaca esta ocupada")
    if i==False:
        print("Esta butaca esta libre")


# #Ejercicio 11
#Vector con 18 valores con numeros aleatorios del 1 al 50
array=[33, 11, 20, 2, 15, 1, 12, 11, 8, 14, 10]
print (array)
min=array[0]

#Recorrer elementos de vector
for elements in array:
    if elements<min:
        min=elements
              
print (f"{min} es el valor minimo")

#Eliminamos el valor minimo del vector
array.remove(min)
print (array)

total=0
for i in array:
    total+=i
print(f"El total de la sumatoria de todas las notas es de: {total}")

average=total/17
print (f"El promedio de todas las notas es: {average}")


#Ejercicio 12
import random

matrix=[]

for rows in range(4):
    rows=[]
    for column in range(3):
        number=int(random.randint(0,3))
        rows.append(number)
    matrix.append(rows)

print (matrix) 

# Ejercicio 13
matrix=[]

for rows in range(5):
    rows=[]
    for column in range(4):
        number=int(random.randint(0,3))
        rows.append(number)
        print (number)
    print (rows)
    matrix.append(rows)
    
print (matrix)

# Ejercicio 14
matrix=[]


for rows in range(4):
    counter_column=0
    counter_rows=0
    rows=[]

    for column in range(3):
        number=int(input("Ingrese un numero: "))
        rows.append(number)
    for number in rows: #Sumatoria de numeros de fila
        counter_rows+=number
    matrix.append(counter_rows)
    
print (f"La sumatoria de filas en la matriz quedaria asi: {matrix}") 
# Me falto la sumatoria de columnas, pero porque no entendi

# Ejercicio 16
matrix=[]

for rows in range(5):
    rows=[]
    for column in range(6):
        number=int(random.randint(1,6))
        rows.append(number)
    matrix.append(rows)

print (matrix)

matrix[4]=[0,0,0,0,0,0]

print (matrix)