class Node:
    def __init__(self,contenido): 
        self.data = contenido
        self.next = None #None ==NULL

class ListaSimplementeEnlazada:
    def __init__(self):
        self.inicio = None

    def insertarAlFinal(self, contenido):
        nuevoNodo= Node(contenido) #Genera el nodo con el dato
        if self.inicio is None: #Si la lista está vacía
            self.inicio = nuevoNodo #El nodo creado se convierte en el primer nodo de la lista
        else:
            actual = self.inicio #Se crea un nodo temporal para recorrer la lista
            while actual.next is not None: #Mientras el siguiente nodo no sea nulo
                actual = actual.next #Se recorre la lista
            actual.next = nuevoNodo #Se agrega el nuevo nodo al final de la lista

    def display(self):
        actual=self.inicio
        while actual:
            print(actual.data, end=" -> ")
            actual=actual.next
        print("None")
    def insertarAlInicio(self, contenido):
        nuevoNodo = Node(contenido)      # Crear el nuevo nodo
        nuevoNodo.next = self.inicio     # El nuevo nodo apunta al primer nodo actual
        self.inicio = nuevoNodo          # El nuevo nodo se convierte en el inicio

    def insertarEnPosicion(self, contenido, posicion):

        nuevoNodo = Node(contenido)

        # Si la posición es 0, insertar al inicio
        if posicion == 0:
            nuevoNodo.next = self.inicio
            self.inicio = nuevoNodo
            return

        actual = self.inicio
        contador = 0

        # Recorrer hasta el nodo anterior a la posición indicada
        while actual is not None and contador < posicion - 1:
            actual = actual.next
            contador += 1

        # Verificar si la posición es válida
        if actual is None:
            print("Posición fuera de rango.")
            return

        # Insertar el nuevo nodo
        nuevoNodo.next = actual.next
        actual.next = nuevoNodo
Lista1=ListaSimplementeEnlazada()

Lista1.insertarAlFinal(10)
Lista1.insertarAlFinal(20)
Lista1.insertarAlFinal(30)
Lista1.insertarAlFinal(40)
Lista1.insertarAlFinal(50)
Lista1.display()
Lista1.insertarAlFinal(60)
Lista1.insertarAlInicio(5)
Lista1.display()
Lista1.insertarEnPosicion(13,3)
Lista1.display()

#Insertar al inicio.
#Insertar al medio.