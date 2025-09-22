import os
PATH = os.path.dirname(os.path.abspath(__file__))
# print(PATH)

#Ejercicio 1

# # Obtiene la ruta absoluta del archivo actual (.py)
# script_dir = os.path.dirname(os.path.abspath(__file__))

# # Une esa ruta con el nombre del archivo que querés abrir
# archivo = os.path.join(script_dir, "Ejercicio_1.txt")

# # Abre el archivo en la misma carpeta que el .py
# with open(archivo, "r") as file:
#     contenido = file.read()

# print(contenido)


#Ejercicio 2

# scrip_dir=os.path.dirname(os.path.relpath(__file__))
# counter=0
# file_paht=os.path.join(scrip_dir,"Ejercicio_2_Numeros")

# with open ("Ejercicio_2_Numeros","a") as file:
#     for i in range(10):
#         file.write(f"Numero {i+1}\n")

# with open("Ejercicio_2_Numeros", "r") as f:
#     print(f.read())


# Ejercicio 3

# with open (PATH+"/Ejercicio_3_colours.txt", "w") as file:   #Siempre se escribe el terminal de un archivo
#     for i in range (5):
#         colours=input("Ingrese un color: ")
#         colours += "\n"
#         content=file.write(colours)

# with open (PATH+"/Ejercicio_3_colours.txt", "r") as file:
#     #content=file.readlines() #Una forma de leer contenido de un archivo
#     for line in file: #Otra forma de leer el contenido de un archivo borrando el sato de linea
#         print(line.strip()) #borra el principio y el final de un string como por ejemplo: \n, \t


# #Ejercicio 4
import os.path
import random
# with open (PATH+"/Ejercicio_4_numbers.txt", "w") as file:
#     for i in range(10):
#         number=random.randint(1,10)
#         file.write (str(number)+'\n')
    
# with open (PATH+"/Ejercicio_4_numbers.txt", "r") as file:
#     content= file.readlines()
# print(content.str)

# counter=0
# for i in content:
#     if int(i)==5: #Esto es mejor que hacer un x.strip()
#         counter+=1

# print (f"La cantidad de veces que aparece el numero 5 en el archivo es {counter} veces")

# Ejercicio 5
# with open (PATH+"/Ejercicio_5_numbers.txt", "w") as file:
#     for i in range(10):
#         number=random.randint(1,10)
#         file.write (str(number)+'\n') #Porque se escribe el str?
    
# with open (PATH+"/Ejercicio_5_numbers.txt", "r") as file:
#     content= file.readlines()
# print(content)

# counter=0
# for i in content:
#     counter+=int(i)
#     print(counter)
# print (f"La sumatoria total de todos los nuemero es: {counter}")

# average=counter/10
# print (f"El promedio de los numeros es: {average}")

# # Ejercicio 6
# import random
# name_file=input("Ingrese un nombre: ")

# def file_creation (name_file):
#     with open (PATH+name_file, "w") as file: # Abrir en modo de escritura al archivo
#         for i in range (250):
#             number=int(random.randint(1,100))
#             file.write(str(number) + "\n") #Escribo el numero en el archivo

#     with open (PATH+name_file, "r") as file: # Abrir en modo de lectura al archivo
#         content=file.readlines()    # Leer lineas de archivo

# file_creation(name_file)

# Ejercicio 7

print ("\n" + "Para agregar productos, presione 1")
print ("Para consultar productos, presione 2")
print ("Para actualizar productos, presione 3")
print ("Para eliminar productos a la base de datos, presione 4")
print ("Para eliminar todos los productos de la base de datos, presione 5")
print ("Para calcular la venta total de un producto, presione 6")
print ("Para calcular la venta total de todos los productos, presione 7")
print ("Para eliminar el archivo, ingrese 8" + "\n")

database="/Ejercicio_7.txt"
option=int(input("Seleccione la opcion que desea hacer en su base de datos: "))

# Crear archivo
with open(PATH+database, "a+") as file:
    pass

def sales_database ():
    
    # Agregar productos a la base de datos
    if option==1:
        with open (PATH+database, "a") as function_1:
            n=int(input("Ingrese la cantidad de productos nuevos a agregar a la base de datos: "))
            
            for i in range (n):
                dict={}

                product_name="Nombre del producto"  # Clave
                x=str(input("Ingrese el nombre del producto: ")) # Valor
                dict[product_name]=x


                total_amount="Cantidad total" # Clave
                y=int(input("Ingrese la cantidad total de ese producto:  "))   # Valor
                dict[total_amount]=y
                

                unit_price="Precio unitario"    # Clave
                z=int(input("Ingrese el precio unitario del producto: "))   # Valor 
                dict[unit_price]=z
                
                
                
                print ("")
                print (dict)
                function_1.write(str(dict)+"\n") 
                
    # Consultar base de datos de productos
    elif option==2:
        with open (PATH+database, "r") as function_2:
            content=function_2.readlines()
        print (content)
        print("")

    # Actualizar base de datos (modificar cada diccionario de un producto)
    elif option==3:
        with open (PATH+database, "r") as funcion_3:    #Leer lineas de archivo de texto para encontrar lo que hay que cambiar
            print (funcion_3.readlines())
            re=input("Ingrese lo que quiere modificar: ")   # Clave a buscar en archivo de texto
            for i in funcion_3:
                if i==re:
                    print (i)
                    # if re==str:
                    #     x1=input("Asignele un nuevo valor a la clave: ")    # Nuevo valor a clave
                    # elif re==int:
                    #     pass       
        
           #Clave a buscar
        # with open (PATH+database,"w") as function_3a:   #Escribir los nuevos valores del diccionario en archivo de texto
        #     pass
                                                     # Nuevo valor a clave
                # dict[re]=x1
    
    # Eliminar productos especificos de la base de datos
    elif option==4:
        pass
    
    
    
    # Eliminar todos los productos de mi base de datos
    elif option==5:
        with open (PATH+database,"w") as function_5:
            pass

        print("Se han eliminado todos los productos de la base de datos")

    # Venta total por producto
    elif option==6:
        pass

    # Venta total de todos los productos
    elif option ==7:
        pass
    
    # Eliminar archivo de texto
    elif option==8:
        os.remove(PATH+database)
    
    #Si no presione ningun numero del 1 al 5
    else:
                print ("Error, por favor seleccione nuevamente un numero")

sales_database()


# # Asi se acceden a diccionarios
# dict={"name":"Juan", "age":20, "Estado civil":"Soltero"}
# print (dict)
# print (dict["name"])

# r=input("Ingrese la clave buscar en los diccionarios para encontrar su clave: ")    #Age



# for i in dict:
#     if i==r:
#         d=int(input("Ingrese el nuevo valor: "))
#         dict[r]=d

# print (dict)
# # print (list[]["Estado civil"])