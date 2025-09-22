# # Ejercicio 1
# class Alumno:
#     # Metodo (Ref.Onj, parametros/atributos)
#     def __init__(self, name, note):

#         #Inicializacion de atributos
#         self.name = name 
#         self.note = note

#     # El def __str__ me muestra un mensaje y no la direccio de memoria cuando se llama al objeto
#     def __str__(self):
#         return f"Nombre del alumno: {self.name} y la nota: {self.note}"
    
#     # Metodo de analizacion de condicion de nota de alumno
#     def condicion(self):
#         if self.note >= 6:
#             print ("Aprobado")
#         else:
#             print ("Desaprobado")

# # Instanciar la clase (crear un objeto) ?
# alumno1 = Alumno("RIcadro arjona", 2)

# #Esto me devuelvo a lo que me retorna la funcion str
# print (alumno1)

# alumno1.note = int(input("Ingrese la nueva nota del alummo: "))
# print(alumno1)

# #Llamo al metodo condicion de los tipo alumno
# alumno1.condicion()

# #Ejercicio 2
# import math

# class Triangulo:
#     def __init__(self, l1, l2, l3):
#         self.l1 = l1
#         self.l2 = l2
#         self.l3 = l3
    
#     def __str__(self):
#         return f"Longitud de lado 1: {self.l1}cm, Longitud de lado 2: {self.l2}cm, Longitud de lado 3: {self.l3}cm"
    
#     def area(self):
#         # Semiperimetro
#         s = (self.l1 + self.l2 + self.l3) /2

#         # Area de mi triangulo con formula de Herón
#         a = (s* (s-self.l1) * (s-self.l2) * (s-self.l3)) **0.5
        
#         print (f"El area del triangulo es de: {a}cm")
        
    
#     def forma(self):
#         if self.l1 == self.l2 and self.l1 == self.l3 and self.l2 == self.l3:
#             print ("Es un triangulo equilatero")
        
#         elif self.l1 == self.l2 and self.l1 == self.l3 and self.l2 != self.l3:
#                 print ("Es un triangulo escaleno")
        
#         else:
#             print ("Es un triangulo rectangulo")
    
#     def perimetro(self):
#         sumation= self.l1 + self.l2 + self.l3
#         print (f"El perimetro del triangulo es de: {sumation}cm")            


# x=int(input ("Ingrese la longitud del lado 1 del triangulo 1: "))
# y=int(input ("Ingrese la longitud del lado 2 del triangulo 1: "))
# z=int(input ("Ingrese la longitud del lado 3 del triangulo 1: "))

# a=int(input ("Ingrese la longitud del lado 1 del triangulo 2: "))
# b=int(input ("Ingrese la longitud del lado 2 del triangulo 2: "))
# c=int(input ("Ingrese la longitud del lado 3 del triangulo 2: "))

# # creo mi primer objeto
# triangulo_1 = Triangulo (x, y, z)
# triangulo_2 = Triangulo (a, b, c)

# # Que me muestre los atributos de ese triangulo
# # print (triangulo_1)

# # Llamo a los metodos
# triangulo_1.area()
# triangulo_1.forma()
# triangulo_1.perimetro()

# triangulo_2.area()
# triangulo_2.forma()
# triangulo_2.perimetro()


# # Ejercicio 3
# class Persona: 
#     def __init__(self, nombre="", apellido="", edad=0, dni=""):
#         self.nombre = nombre
#         self.apellido = apellido
#         self.edad = edad
#         self.dni = dni
    
#     def mostrar(self):
#         return f"Nombre: {self.nombre}\n Apellido: {self.apellido}\n Edad: {self.edad}\n DNI: {self.dni}"
    
#     def esMayorDeEdad(self):
#         if self.edad >= 18:
#             print (f"{self.nombre} es mayor de edad")
        
#         else:
#             print (f"{self.nombre} no es mayor de edad")
#         pass

# #Asigando valores a atributos
# x=(input(f"Ingrese el nombre de la persona: "))
# y=(input(f"Ingrese el apellido de la persona : "))
# w=int(input(f"Ingrese la edad de la persona : "))
# z=(input(f"Ingrese el DNI de la persona : "))

# persona_1 = Persona (x,y,w,z)
# persona_1.esMayorDeEdad()
# print ()

# a=(input(f"Ingrese el nombre de la persona: "))
# b=(input(f"Ingrese el apellido de la persona: "))
# c=int(input(f"Ingrese la edad de la persona : "))
# d=(input(f"Ingrese el DNI de la persona : "))

# persona_2 = Persona (a,b,c,d)
# persona_2.esMayorDeEdad()


# # Ejercicio 4

# class Solar_sistem:
#     def __init__(self, nombre = "", satelites = int(0), masa = float(0), volumen = float(0), diametro = int(0), distancia_media_sol = int(0), tipo_de_planeta = "", observable_a_simple_vista = False):
#         self.nombre = nombre
#         self.satelites = satelites
#         self.masa = masa
#         self.volumen = volumen
#         self.diametro = diametro
#         self.distancia_media_sol= distancia_media_sol
#         self.tipo_de_planeta = tipo_de_planeta
#         self.observable_a_simple_vista = observable_a_simple_vista

#     def __str__(self):
#         return f"Nombre: {self.nombre}\n Cantindad de satelites: {self.satelites}\n Masa: {self.nombre}kg\n Volumen: {self.nombre}km^3\n Diametro: {self.diametro} km\n Distancia media al sol: {self.distancia_media_sol} millones de kilometros\n Tipo de planeta segun su tamaño: {self.tipo_de_planeta}\n Observable a simple vista: {self.observable_a_simple_vista}"
        
#     def densidad (self):
#         d = (self.masa)/(self.volumen)
        
#         print (f"La densidad de {self.nombre} es de {d} kg/m^3")
        
#     def exterior (self):
#         if self.distancia_media_sol > 314155527:
#             print (f"El planeta {self.nombre} se encuentra afuera del sistema solar")
        
#         else:
#             print (f"El planeta {self.nombre} se encuentra dentro del sistema solar")

    
# planeta_1 = Solar_sistem(nombre = "Tierra", satelites = 1, masa = 5.97e24, volumen = 1.08321e12 , diametro = 12742, distancia_media_sol = 150, tipo_de_planeta = "Terrestre", observable_a_simple_vista =True)
# planeta_2 = Solar_sistem(nombre = "UTF-87", satelites = 0, masa = 1, volumen = 1 , diametro = 0, distancia_media_sol = 314155528, tipo_de_planeta = "Terrestre", observable_a_simple_vista =False)

# planeta_1.densidad()
# planeta_2.densidad()
# print ()
# planeta_1.exterior()
# planeta_2.exterior()


# Ejercicio 5 (QUEDO MAL)

lista_total_vehiculos=[]

class Vehiculos:

    def __init__(self, marca, modelo, patente, color):
        self.marca = marca
        self.modelo = modelo
        self.patente = patente
        self.color = color

  
        
def total_marcas_vehiculos ():
    for vehiculo in lista_total_vehiculos:
        print(vehiculo.marca)


def cantidad_distintas_marcas_vehiculos ():
    conteo = {}

    # Recorremos una lista de marcas
    for vehiculo in lista_total_vehiculos:
        if vehiculo.marca in conteo:
            conteo[vehiculo.marca] += 1   # Si ya existe, sumo 1 {ford:3,}
        else:
            conteo[vehiculo.marca] = 1    # Si no existe, arranca en 1

    return conteo

def cantidad_vehiculos():
   
    marca = input("Ingrese la marca que desee para su auto: ")
    modelo = input("Ingrese el modelo que desee para su auto: ")
    patente = input("Ingrese el patente de 3 letras y 3 numeros que desee para su auto: ")
    color = input ("Ingrese el color que desee para su auto: ") 

    auto = Vehiculos(marca, modelo, patente, color)
    lista_total_vehiculos.append(auto)


while True:
    option=input("\n ====================================================== \nIngrese 1 Si quiere crear un vehiculo \nIngrese 2 Para ver todas las marcas de los vehiculos \nIngrese 3 para ver la cantidad distintas de vehiculo \nIngrese 4 para salir \n\nIngrese su opcion: ")
    print ("\n ======================================================")
    if option == "1":
        cantidad_vehiculos() 
    elif option == "2":
        total_marcas_vehiculos()
    elif option == "3":
        print(cantidad_distintas_marcas_vehiculos())
    else:

        print ("\nFin\n")
        print("")
        break
    

    


# Pilas y colas

# llamar 
        # for marca in lista_marcas_vehiculos:
        #     if marca == marca:
        #         marca=0
        #         marca =+ 1

        #     elif marca != marca:
        #          toyota =+ 1
        #     else:
        #         chevrolet =+1
        # print ("La cantidad de vehiculos con la marca Ford es de: {} autos\n La cantidad de vehiculos con la marca Ford es de: {} autos\n La cantidad de vehiculos con la marca Ford es de: {} autos\n")
         

# auto1 = Vehiculos ("Toyota", "Corolla", "ABC123", "Rojo")
# listavehiculos.append(auto1 )

# auto2 = Vehiculos ("Ford", "Fiesta", "XYZ789", "Azul")
# listavehiculos.append(auto2)

# auto3 = Vehiculos ("Toyota", "Hilux", "JKL456", "Blanco")
# listavehiculos.append(auto3)

# auto4 = Vehiculos ("Chevrolet", "Onix", "MNO321", "Negro")
# listavehiculos.append(auto4)

# auto5 = Vehiculos ("Ford", "Focus", "QWE654", "Gris")
# listavehiculos.append(auto5)