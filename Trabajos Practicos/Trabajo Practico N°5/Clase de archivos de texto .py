file_name = "mi_archivo.txt"
file = open(file_name, "r")
print (file_name) #Error

#Elimina todo el resto
#cursor sobreescribe todo
file.write("Otro texto")

#a = puntero al final del texto de mi archivo txt
file = open(file_name, "a")


#w escribe al principio del cursor, y agrega texto sobreescribiendo todo mi texto de mi archivo de texto
#a escribe y agrega texto al final de mi archivo de texto

#
file = open(file_name, "a")
name= input ("Ingrese su nombre: ")
file.write (f"{name}\n")

#Error
my_file = "mi_archivo.txt"
file = open (my_file, "a")
name= input ("Ingrese su nombre: ")
file.write (f"{name}\n")

#
file_name= "mi_archivo.txt"
file = open(file_name, "r")
print (file.read())

file.close

#
file_name= "mi_archivo.txt"
file = open(file_name, "r")
print (file.readline()) # lee una sola linea

file.close

#
file_name= "mi_archivo.txt"
file = open(file_name, "r")
print (file.readlines()) # todo es una sola linea

file.close

#
file_name= "mi_archivo.txt"
file = open(file_name, "r")
for line in file:   # ir viendo linea por linea mi archivo de texto
        line = line.strip() #Eliminar todo al principio un al final de un str, osea elimina los \n
        print (line)


file.close

#
with open (file_name, "r") as file: #Genera un bloque de codigo     #as file= donde queremos guaradar?
        for line in file:
                line = line.strip() 
                print (line)

#Persistencia de datos
import os 

if os.path.exists(file_name):
        print ("Nuestro archivo existe")

else: 
    print("Nuestro archivo no existe")

#
import os 

if os.path.exists(file_name):
        print ("Nuestro archivo existe")
        os.remove

else: 
    print("Nuestro archivo no existe")

#
import os 

with open (file_name, "r") as file: #Genera un bloque de codigo     #as file= donde queremos guaradar?
        pass #evitar error si no lo escribo     #Dejo armado todo para luego terminar de usar, # Usarlo mucho en funciones

ruta=os.path.abspath(file_name)
