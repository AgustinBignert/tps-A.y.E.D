
# Vector
#Espacio en la memoria, Unica dimencion
array_int=[1,5,8,9]
#Agregar elementos del mismo tipo a una lista 
print (array_int)
array_int.append(4)
print(1)


#Metodo de recorrer elementos de lista: con for
for element in array_int:
    print(element)

#Metodo de recorrer elementos de lista: con range
for index in range(len(array_int)):
    print(array_int[index])
    # Imprime las posiciones de los elementos, 0;1;2;3;4

#Vector de tring
array_str=[["Juan", "Pedro", "Luis"]]


# Matriz
# Bidimensionales (filas y columnas), conj de elemenntos homogeneos, se represneta atraves de lista dentro de otra lista
matrix=[[0,1,2,3,],[4,5,6,7],[8,9,10,11]]
print (matrix)

# Primer corchete a que elemento de la fila de la matriz
# Segundo corchete a que elemento de la columna de la matriz
matrix[0][1]

#Modificar elemetnos de una matriz
matrix[0][1]=14
print (matrix)

matrix[1][3]=15
print (matrix)

# Modificar una fila entera 
matrix[0]=[2,3,8,6]

# Moficar una columna entera: con un for


# 
Students=[["Lopez","Carlos","18"],["Ruiz","Carla","19"],["Perez", "Martina", "20"]]
print (Students[0])
print (Students[1][2])
print (Students[2][1])
print (Students)

#Rellenar matrices
matrix=[]

# un for para la fila y un for para la columna ?
for row in range(2): # Filas
    rows=[] # Genero un vector vacio
    for column in range (3): #Columnas
        rows.append(0)
    matrix.append(rows) # Agrego el vector (fila) a la matriz
    # Si quisiera agregar elmentoqs que yo quiera a las filas o columnas agrego un input

print (matrix)

#?
matrix=[]

for row in range(2): # Filas
    rows=[] # Genero un vector vacio, #
    for column in range (3): #Columnas
        number=int(input("Ingrese los numeros enteros que desee"))
        rows.append(number)
    matrix.append(rows) # Agrego el vector (fila) a la matriz
    # Si quisiera agregar elmentoqs que yo quiera a las filas o columnas agrego un input

print (matrix)


#?
matrix=[]
  
for row in matrix: # Filas
    print (row)


#?
matrix=[]

rows=len(matrix)
for row in range (rows):
    print (matrix[row])


#? 
matrix=[]

rows=len(matrix)
column=len(matrix[0])

for row in range (rows):
    for column in range (column):
        print(matrix[row][column])


# Matrices multidimensionales = 3 dimensiones (Cubo de rubik)
