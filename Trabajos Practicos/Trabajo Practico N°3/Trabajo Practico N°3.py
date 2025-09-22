# Ejercicio 1
months=("enero", "febrero", "marzo", "abril")
print(months[0])
print(months[-1])

#Ejercicio 2

tuple1=(1,2,3)
tuple2=(4,5,6)

tuple3=(tuple1 + tuple2)
print(tuple3)

#Ejercicio 3
numbers=(1,2,3,4,5)

new_numbers=(1,2,4,5)
print (new_numbers)

#Ejercicio 4
fruits = ("manzana", "banana", "naranja", "pera")
for index in fruits:
    print(index)


#Ejercicio 5
diccionarie={}
name=[]
note=[]

for i in range(2):
    name=input("Ingrese el nombre del estudiante: ")
    note=int(input("Ingrese la nota de examen del estudiante: "))

    diccionarie[name]=note

questoion=input("Ingrese el nombre del estudiante a saber la nota: ")

print(diccionarie[questoion])

#Ejercicio 6
movie = {"titulo": "El padrino", "director": "Francis Ford Coppola", "año": 1972}

print(movie["director"])

movie["año"]=1974

print(movie["año"])

#Ejercicio 7
diary = {"Juan": 47074963, "María": 46893258, "Pedro": 47123654}

del diary["María"]

print (diary)

#Ejercicio 8
ages = {"Juan": 30, "María": 25, "Pedro": 35}

ages["Ana"]=28

print(ages)

for nombre , edad in ages.items():
    print(nombre , edad)