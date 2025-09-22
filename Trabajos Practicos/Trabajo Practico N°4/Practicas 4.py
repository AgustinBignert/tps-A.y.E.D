# Tuples/duplas 
# son listas que no se les puede modificar su tamaño

my_tuples= (123,213,321) # esuna tupla, se usa con parentesis

my_tuples2= 321,432,543 # otra forma de escribirlo 

print (my_tuples[1]) # aca podemos seleccionar una valor de la tupla

# des-estructurar una tupla
my_tuples_dimensions= 323,434,545  # aca tenesmos una tupla
length, width, height= my_tuples_dimensions # le podemos asignar una variable a cada valor de la tupla
print ('las dimensiones son {0}x{1}x{2}'.format(length, width, height)) # imprimimos los valores 

# conjuntos 
my_list= [1,4,1,42,5,78,6,6,6]
list_unique= set (my_list) # esto va a eliminar los numeros repetidos
print (list_unique) # esto devuelve un conjunto, no una lista ni una tupla

new_list= list(list_unique) # aca transforme el conjunto en una lista 

new_set= {1,4,6,8,3,4,2,10}
print(new_set) # aca elimina automaticamente los numeros repetidos y los ordena tambien


# diccionary/diccionarios
# esta compuesto por un conjunto 'clave : valor' o 'key : value'
# la llave NO puede ser repetida en ningun otro lado del codigo

my_dict= {'oxigeno': 2, 'carbono' : 7 } # aca hay 2 elementos 

print(my_dict['oxigeno']) # esto es para obtener el valor de un diccioario, se usa la "llave"

# para cambiar el valor de la clave
my_dict['oxigeno'] = 12 # ahora el valor no es 2 sino 12

my_dict['helio']= 6 # en este caso si no esta en el diccionario, esto lo añade automaticamente

elem_quimico= {'oxigeno': {'num' : 2, 'peso' : 76, 'color' : 4, 'simbolo' : 'O'}} #este es otro diccionario pero con mas informacion
print(elem_quimico['oxigeno']['simbolo'])# aca estamos seleccionando una 'key' (oxigeno) y estamos pidiendo la 'key' que esta dentro (simbolo)

helio={'number': 2}
elem_quimico [helio]= helio # añado un nuevo diccionario al otro diccionario


# iterar en tuplas 
for key, value in elem_quimico.items():  # aca separamos las claves 'key' y los valores 'value'
    print('los valores son {1} y las llaves son {0}'.format(key, value))

# no esta completo
    for key, value in elem_quimico.items():
        print('informacion de {0}'.format(key))
        for k, v in value.items:
            print('los valores son {1} y las llaves son {0}'.format(k, v))
# aca separamos las llaves y los valores de un dicionario, pero en valore hay un diccionario, entonces los volvemos a separar


for key, value in elem_quimico.items():
    print('los valores son {1} y las llaves son {0}'.format(key, value['number']))
# otra forma 