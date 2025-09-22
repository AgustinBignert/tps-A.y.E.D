# #Ejercicio 1.a
x=int(input("Ingrese un numero: "))

def cuadrado123(x):
    #Elevar un numero es con **
    return x**2
    # Respueta: No muestra el print, porque es como si el mismo print se anularia luego de el return
print (cuadrado123(x))

#Ejercicio 1.b
x=int(input("Ingrese un numero: "))
y=int(input("Ingrese un numero: "))
z=int(input("Ingrese un numero: "))

def cuadrado12(x,y,z):
    xn=x**2
    yn=y**2
    zn=z**2

    return xn, yn, zn
print (cuadrado12(x,y,z))
# Respuesta: No hubo ningun cambio

# Ejercicio 2.a
n=2
def cuadrado1(n):
    return n**2 
print (cuadrado1(n))

# Ejercicio 2.b
n=2
def cuadrado2(x):
    n=3
    return n**2  

print (cuadrado2(n))

# Ejercicio 2.b
n=2
def cuadrado(x):
    global n
    n=5
    return n**2  

print (cuadrado(n))

# Respuesta: Para modificar una variable global, debo modificarla con el global dentro de la funcion

# Ejercicio 3
# Respuesta: la variable frase del codigo en pantalla, es una variable local, por lo que tomara el valor de frase dentro de la funcion

# Ejercicio 4
x=3
def f():
    y=x+1
    print (x)   # La funcion toma el valor de la variable x, del valor de la variable global
    # Si la variable no esta definida dentro de la funcoin la busca afuera de la funcion

    def g():
        x=1
        print(y)
        print (x) #A la variable x toma el valor de la variable local porque la misma esta definida detrno de la funcion
    g()
f()

# Ejercicio 5
def calculus1(x):
    area=x**2
    surface= 4*x
    return area, surface

print (calculus1(int(input("Ingrese un valor para representar un lado de un cuadrado: "))))

# Ejercicio 6

def calculus2(x):
    counter=0
    for i in range (11):
        result=x*counter
        print(result)
        counter+=1

    
calculus2(int(input("Ingrese un numero que desee saber su tabla de multiplicar: ")))

# Ejercicio 7
def cuadrante(x,y):
    if x>0 and y>0:
            print ("El par ordenado esta en el primer cuadrante")

    elif x<0 and y>0:
            print ("El par ordenado esta en el segundo cuadrante")

    elif x<0 and y<0:
            print ("El par ordenado esta en el tercer cuadrante")

    elif x>0 and y<0:
            print ("El par ordenado esta en el cuarto cuadrante")
    else:
           print("El par ordenado esta en el origen")
    return (x,y)


x=int(input("Ingrese el primer numero del par odenado: "))
y=int(input("Ingrese el segundo numero del par ordenado: "))

print(cuadrante(x,y))

# Ejercicio 8
x=int(input("Ingrese un numero para que sea la abse de la potencia: "))
n=int(input("Ingrese el exponente al que estara elevado la base: "))

def potenciacion(y=x**n):
    result=y=x**n
    if n<0:
        print("No se puede calcular la potencia de un exponente negativo")
    return result

print (potenciacion())      

# Ejercicio 9
word=input("Ingrese una palabra que desee: ")

def letter(word):
    counter=0
    for i in word:
        if i=="a":
            counter+=1
    return counter

print(f"La cantidad de veces que aparece la letra a en la palabra {word} es: {letter(word)}")     #Se pueden llamar funciones desde aca tambien

# Ejercicio 10
list_of_words=[]
word1=input("Ingrese una palabra que desee: ")
leter=input("Ingrese una letra que desee: ")

for i in range (10):
        list_of_words.append(word1)
        
print (list_of_words)

def words():
        counter=0
        for w in list_of_words:
            for i in w:
                if i==leter:
                    counter+=1
        return counter 

print(f"La cantidad de veces que aparece la letra {leter} en la palabra {word1} es: {words()}")   

# Ejercicio 11
number=int(input("Ingrese un numero que desee: "))

def boolean_value ():
    result= number % 2 == 0
    if number % 2 == 0:
        result=True
        x="numero entero par"
    else:
       result=False
       x="numero entero impar"

    return x, result 

print (f"El numero {number} es un: {boolean_value()} ")


# Ejercicio 12
def pyramid ():
    character=str(input("Ingrese un caracter que desée: "))  #caracter de piramide
    number=int(input("Ingrese un numero que usted desee: "))    #Ancho de piramide
    list=[]

    for i in range(number+1):
        list.append(character)
    for j in list:
        list.remove(character)
        if list==[]:
            break

        print (list)
        
pyramid()

# Ejercicio 13
def prime_numbers ():
    k=int(input("Ingrese un numero para saber si es primo o no: "))
    number_of_divisible_numbers=0
    number_of_non_divisible_numbers=0
    # list_results=[]

    for i in range (1,100):
        result=float(k%i)

        if result==0:
            number_of_divisible_numbers+=1
        else:
            number_of_non_divisible_numbers+=1

    if number_of_divisible_numbers==2:
        print(f"{k} es un numero primo")
        k=True
    
    elif number_of_non_divisible_numbers>=0:
        print (f"{k} es un numero compuesto")
        k=False
    
    return k

print(f"{prime_numbers()}")

# Ejercicio 14
def numbers():
    x=int(input("Ingrese un numero que desee: "))
    y=int(input("Ingrese un numero que desee: "))

    if x>y:
        print(f"{x} es mayor que {y}")

    elif x==y:
        print (f"{x} es igual a {y}")
    
    else:
        print(f"{y} es mayor que {x}")

numbers()

# Ejercicio 15
def average():
    n=int(input("Ingrese el numero que determinara la cantidad de numero a sacar su promedio: "))
    counter=0

    for i in range (n):
        x=int(input("Ingrese un numero que desee: "))
        counter+=x

    average=float(counter/n)

    return average

print (f"El promedio de la sumatoria de los numeros es {average()}")

# Ejercicio 16
def binary_number ():
    list = []
    counter_0=0
    counter_1=0
    digits = int(input("Ingrese la cantidad de dígitos que desee para su número: "))
    

    for i in range(digits):
        d = str(input(f"Ingrese el dígito #{i+1}: "))
        list.append(d)      # aca lo guardamos como cadena
    # unimos todo y convertimos a entero
    number = ("".join(list))
    
    for i in list:
        if i == "0":
            counter_0+=1
        else:
            counter_1+=1

    if counter_0==counter_1:
         print (f"El numero {number} tiene la misma cantidad de ceros que de unos")
    else:
         print (f"El numero {number} no tiene la misma cantidad de ceros que de unos")

binary_number()

# Ejercicio 17
chain=input("Ingrese una palabra: ")
character=input("Ingrese un caracter que desee: ")

def characters_chain(chain, character):
    counter=1

    for i in chain:
        print (i)
        if i!=character:
            counter+=1
            continue
    
        else:
            break
        
    return counter
    
print(f"La posicion del caracter en la cadena es {characters_chain (chain,character)}")

# Ejercicio 18
import random

v1=[1,2,3]
v2=[3,4,5]
print (v1, v2)

x=bool(random.randint(0,1))
print(x)

common_values=[]
values_not_in_common=[]

def h(v1,v2,x):

    if x==True:
        for i in v1:
            pass
            for j in v2:
                pass
                if i == j:
                    common_values.append(i)
        print(f"Los numeros comunes entre los vectores son: {common_values}")

    elif x==False:
        for k in v1:
            if k not in v2:
                values_not_in_common.append(k)

        for l in v2:
            if l not in v1:
                values_not_in_common.append(l)

        print (f"Los numeros no comunes entre los vectores son:{values_not_in_common}")

h(v1,v2,x)

# Ejercicio 21
import random

def game():
    player_1=0
    player_2=0

    wins_player_1=0
    wins_player_2=0

    counter=0
    
    for i in range (3): # Numero de partidas
        counter+=1
        print(f"Intento numero {counter}")
        # Eleccion de jugada de player 1
        player_1=random.randint(1,3)

        if player_1==1:
            player_1="Piedra"
        elif player_1==2:
            player_1="Papel"
        else: 
            player_1="Tijera"
        print (f"El jugador 1 eligio: {player_1}")
        
        # Eleccion de jugada de player 2
        player_2=random.randint(1,3)
        
        if player_2==1:
            player_2="Piedra"
        elif player_2==2:
            player_2="Papel"
        else: 
            player_2="Tijera"
        print (f"El jugador 2 eligio: {player_2}")

        # Reglas del juego
            # Piedra
        if player_1=="Piedra" and player_2=="Tijera":
            wins_player_1 +=1
        elif player_1=="Piedra" and player_2=="Papel":
            wins_player_2 +=1

            # Papel
        elif player_1=="Papel" and player_2=="Piedra":
            wins_player_1 +=1
        elif player_1=="Papel" and player_2=="Tijera":
            wins_player_2 +=1

            # Tijera
        elif player_1=="Tijera" and player_2=="Papel":
            wins_player_1 +=1
        elif player_1=="Tijera" and player_2=="Piedra":
            wins_player_2 +=1
        
        if i == range(3):
            break
        else:
            print (f"Jugador 1 va: {wins_player_1} y jugador 2 va: {wins_player_2}")
            print ("")


    if wins_player_1 > wins_player_2:
        print ("El jugador 1 le gano al jugador 2")
        print("") 

    elif wins_player_1 == wins_player_2:
        print("Hubo empate entre ambos jugadores")
        print("")   

    else:
        print ("El jugador 2 le gano al jugador 1")
        print("") 


game()
