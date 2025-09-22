# estructuras de datos simples (para almacenar mas de un dato en una variable)

# listas 
my_list = [1, 2, 5, 'texto', True, [4, 5]] # dentro pondremos datos, se pueden poner texto - numeros - boleanos - valores logicos - sub-listas -
print (my_list)

print (my_list [3]) # imprime el valor que esta en la posicion 3

print (my_list [2:5]) # imprime el segmento desde 2 y 5 (aclaracion imprime el valor anterior a 5)
# si no se pone nada en el primero, va desde el inicio hasta la posicion indicada
# si no se pone nada al final, va desde el valor asignado hasta el final
# si queremos imprimir un valor dentro de la sub-lista usamos "print (my_list [5][1])" aca vamos al valor 5 (la sub-lista) y dentro el valor en la posicion 1


# para cambiar un valor de la lista
new_list = my_list
new_list[3] = 'nuevo texto' # es como si actualizaras la lista, no cambias la lista completa sono q un valor
print (my_list) # si queremos mostrar el valor actulizado, en este caso ponemos "print (my_list[3])"

#si queremos guardar la lista original y seguir actualizando la otra
new_list = my_list.copy() # tenemos 2 listas, la original y la nueva
# siempre conviene tener una copia de seguridad :)

#iterar sobre listas 
for element in my_list:
    print (element)

# para poder obtener cada elemento de una lista (otra forma)
for index in range(len(my_list)):
    print (my_list[index])

# agregar un elemento nuevo a una lista ya creada 
my_list.append(False) # aca estoy ingresando una condicion logica nueva
print(my_list)

# para agregar a una nueva lista, elementos intercalados de dos listas ya creadas 
list8= ['haburguesas', 'papas fritas', 'panchos']
list9= ['tomates', 'lechuga', 'zanahorias']
list10= []
for element in range(len(list8)):  #range(len(list8)) devuelve una secuencia de números desde 0 hasta el largo de la lista menos 1.
    list10.append(list8[element])  #Como ambas listas tienen el mismo tamaño, usamos cualquiera de las dos (en este caso, list8)
    list10.append(list9[element])
print(list10)

# agregar un elemento nuevo en un orden especifico a una lista ya creada 
my_list.insert(2, 'soy yo') # aca estoy ingresando un texto en la posicion 2 y los demas solo se mueven de posiscion
print(my_list)

# para eliminar un valor de la lista 
my_list.pop() # aca elimina el Ultimo valor de la lista

 # para borrar un valor especifico
my_list.pop(3) # aca eliminamos el valor en la posicion 3 (es un pop con index)

 # otra forma
my_list.remove(5) 

# para importar la libreria Random (aleatorio)
import random

# para seleccionar un valor de una lista dentro de otra lista 
lista= [1,3,4,[66,77,88]]
print(lista[3][1])