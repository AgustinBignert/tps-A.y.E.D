class Pila_1:
    def __init__(self):
        self.items=[]
    
    def push(self):
        self.items=[]
        element=(input("Ingrese un elemento para separarlo con letras a la pila: "))
        letters=list(element)
        self.items.append(letters)        
        print("")

    def view(self):
        return print(f"{self.items}\n")
    
    def inverted(self):
        letters=self.items[::-1]
        word="".join(letters)
        self.items.append(word)

        # letters = self.items[::-1]
        # word = "".join(str(letra) for letra in letters)  # Asegura que sean strings
        # self.items.append(word)
        print("La pila ya esta invertida\n")  # No necesitas return aquí
    

    

    
    
pila_1= Pila_1()

while True:
    print ("====================\nIngrese 1: Para agregar elementos a la pila\nIngrese 2: Para mirar la pila\nIngrese 3: Para invertir la pila\nIngrese 4: Para salir\n")
    n=int(input("Ingrese la opcion que desee: "))
    print ("====================\n")

    if n==1:
        pila_1.push()

    elif n==2:
        pila_1.view()
    
    elif n==3:
        pila_1.inverted()

    else:
        print(f"Fin\n")
        break