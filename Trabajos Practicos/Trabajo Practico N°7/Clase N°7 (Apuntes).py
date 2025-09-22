#Como Pasar objetos e la vida real a pythomn



class Person0: #El codigo es Class Persona: (Persona siempre va con mayuscula la primera letra)
    def __init__ (self,name,age, height): #Las personas o las cosas son objetos que tiene atributos (caracteristicas) y metodos (acciones)
        self.name = name
        self.age = age
        self.height = height
    def walk (self):
        print ("estamos")

persona_1 = Person0("Jose",40,1.93)
print (persona_1) #ahi este codigo me muestra como que la persona o objeto esta guardada en un lugar de la memoria


#Si quiero que ya me muestre los atributos de los objetos
class Person1:
    def __init__ (self,name,age, height):
        self.name = name
        self.age = age
        self.height = height
    def walk (self):
        print ("estamos")

persona_1 = Person1("Jose",40,1.93) #Asi seria

print (persona_1)
print (persona_1.name) #Ahi te aparece lo mismo que antes pero con el nombre de esa persona o objeto.


class Person2:
    def __init__ (self,name,age, height):
        self.name = name
        self.age = age
        self.height = height
    def walk (self):
        print ("estamos")

persona_1 = Person2("Jose",40,1.93)
print (persona_1)
print (f"nombre:{persona_1.name}, Edad: {persona_1.age} y altura: {persona_1.height}") #ahi me muestra todos los atributos de la persona


class Person3:
    def __init__ (self,name,age, height):
        self.name = name
        self.age = age
        self.height = height
    def walk (self):  #aca estaria haciendo una accion dentro de esta clase)
        return "estamos" #aca cambia por return para que no haya problema en el codigo y reemplaza la utilidad del print
    
persona_1 = Person3("Jose",40,1.93)

print (persona_1)
print (f"nombre:{persona_1.name}, Edad: {persona_1.age} y altura: {persona_1.height}")
print (persona_1.walk())
#DATO IMPORTANTE:
#Yo puedo crear otra persona con el mismo nombre y mismos atributos PERO serian  distintos objetos porque ocupan un distinto espacio de memoria
#El self lo que hace es reemplazar el (persona_1) a donde dice self


class Person4:
    def __init__ (self,name = None,age = None, height = None): #el "None" sirve para que esa variable no tenga un valor especifico (por asi decirlo lo iguala a 0) para que no se confunda con persona_2

        self.name = name
        self.age = age
        self.height = height
    def walk (self):  #(aca estaria haciendo una accion dentro de esta clase)
        return "estamos" #aca cambia por return para que no haya problema en el codigo y reemplaza la utilidad del print

persona_1 = Person4("Jose",40,1.93)
persona_2 = Person4("Peíto",35,1.80)

print (persona_1)
print (f"nombre:{persona_1.name}, Edad: {persona_1.age} y altura: {persona_1.height}")
print (persona_1.walk())
print (persona_2)
print (f"nombre: {persona_2.name}, Edad: {persona_2.age} y altura: {persona_2.height}")


#ahora para que no me aparezca el espacio de memoria se pone __str__
class Person5:
    def __init__(self,name = None,age = None, height = None): #el "None" sirve para que esa variable no tenga un valor especifico (por asi decirlo lo iguala a 0) para que no se confunda con persona_2
        self.name = name
        self.age = age
        self.height = height #aparece error pero el codigo esta bien, lo que esta mal es que no se puede
        #volver a poner la misma clase, pero el codigo esta bien escrito.

    def __str__ (self):
       return f"Nombre:{self.name}, Edad: {self.age}, altura: {self.height}"

    def walk (self):  #(aca estaria haciendo una accion dentro de esta clase)
        return "estamos" #aca cambia por return para que no haya problema en el codigo y reemplaza la utilidad del print

persona_1 = Person5("Jose",40,1.93)
persona_2 = Person5("Peíto",35,1.80)

print (persona_1)
print (f"nombre:{persona_1.name}, Edad: {persona_1.age} y altura: {persona_1.height}")
print (persona_1.walk())
print (persona_2)
print (f"nombre: {persona_2.name}, Edad: {persona_2.age} y altura: {persona_2.height}")

from persona import Person
from university import University


class University:
    def __init__(self):
        self.students = []

    def add_student(self,student):
        self.students.append(student)

utn = University()
persona_1 = Person("jose",40)
persona_2 = Person("maria",20)
persona_3 = Person("antonieta",30)
utn.add_student(persona_1)
utn.add_student(persona_2)
utn.add_student(persona_3)

for student in utn.students:
    print (student)
