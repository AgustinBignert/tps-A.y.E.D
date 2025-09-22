# Encapsulamiento: Ocultar info hacia el exterior(otras clases, otras apps)
class Person:
    def __init__(self, name, age):
        
        pass

#Creo objeto

# Acceder afuera de la clase a un atributo

# Restrigir, edad=-21. No if. ENcapsular no modificar algunos metodos y atributos. Python no deja. Se da en Java o C#
  


# Sintaxis de encapslamientpo en lenguajes
    # Java o C#
        #public int 

        #  Tipos de modificadores de acceso para metodos y atributos (No existe en python)
            # public: Se puede acceder a ese atributo de cualquier clase
            # private: Solo puede acceder a ese atributo la propia clase
            # pretected: Propia clase y clases heredadas (calsse padre, clase hijo) (ramas en freemind)


# En python
    # public: self.name
    # private: self.__name
    # protected: self._name

# Se pueden generar nuevos atributos desde el molde objeto

# Metodo especial 
    #__slot__= ("__name" , ""). NO permite generar nuevos atributos desde el objeto (afuera de la clase)

# Atributos
    # Asignarle o agregarle un valor a los atributos

# Metedos por convecion para acceder a atributos privados
    # Getter: Si un modificador de acceso e. Es un metodo de la misma clase que pone desde privado a publico apra poder acceder desde afuera a atriutos de una clase
        # Sintaxis: def get_age (self)
    
    # Setter:
        # Sintaxis: 
    # A traves de esto metodos puedo asignarles condiciones a a tributos 

    
    # Setter:

# Herencia -> Permite heredar atributos o metodos
    # Sirve para duplicar clases pero ponerle distinto nombre (padre, hijo)
    # Reutilizar?
    # Sintaxis:
        # class Animal {padre}
        # class Gato(Animal) {hijo}: tomara atributos de padre
            # pass

   

    

# Apuntes y dudas

    # jfioejfiw

    # Que es el Slot?
        # 
    
    # Que es el getter y el setter?
        # 

    # Diferencia entre getter y setter?: 
        # Gett: Obtener o retornar el valor de un atributo, agarra valores y los replica
        # Sett: Setiamos (asignamos) un valor de un atributo 

    # Como hago para que en herencia el hijo tenga los atributos de una objeto padre pero que el hijo tenga otros artibutos en particular
        # super().__init__ : El super lo que hace es que asigna los valores de los atributos padre

    # Poliporfismo:
        # A cada clase le puedo dar un comportamiento/accion distinta