#Data types; 
# Enteros
number = 5

CONSTATE= 100
#constantes se declaran en mayusculas

#Float
numer_float=4.5
#Float: numeros decimales, se escriben con punto

#String, Cadena de texto, con comillas dobles
message= "Esto es un mensaje"

#Boleans, V o F, 0 o 1
booleans=True

print(number)
print (message)
print("Esto es un mensaje")

#No usar esta forma
print ("Este es el valor de la variable: ", number)

#Esto me va a dar error
print ("Esto es un mensaje" + number)
#Usar tipo de variable con cadenas del tipo de variable del inicio, no puedo concatenar un tipo de variable con otro tipo de variable

#Arreglo de error
print ("Esto es un mensaje" + str(number))

#el comando Type me devuelve el tipo de dato que es una variable
print(type(number))
print(type(message))

#Formas de dar formatos a textos 
    #Primer formato
print("el valor es de: %d, y esto muestra message %s" %(number, message))
# %d=enteros; %s=streangs y booleans; %f=flotantes
# ingenieros en sistemas= aprendizaje autonomo

    #Segunda formato 
print ("el valor de number : {}, valor de message: {}".format(number,message))

    #Tercera forma 
print(f"valor de number {number}, valor de message {message}")


name=input("ingrese su nnombre: ").capitalize
print("Hola {name}, como te va?")

number1=int(input("ingrese el numero 1"))
number2=int(input("ingrese otro numero"))
result= number1 + number2
print(f"La suma es: {result}")

#int: tipo de dado o tipo de funcion que convierte valores a valores numericos enteros. con Float es lo mismo
#Error Sintatico: una instruccion mal escrita
#Error Sematico: Lo escribi bien, pero tengo un resultado dsistinto a esperado por un error logico del programador
#.:Forma de metodos de cadenas, es asi como se escribe la funcion
#f:forma de salida de datos, es asi como se escribe la funcion