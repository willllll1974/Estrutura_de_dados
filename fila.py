from nodo import Nodo

class Fila():
    def __init__(self):
        self.inicio = None
        self.final  = None

    def vazia(self):
        return self.inicio == None

    def enfileirar(self,info):
        novo = Nodo(info)
        if not self.vazia():
            self 
            self.final.prox = novo
            self.final = novo
        else:
            self.inicio = novo
            self.final  = novo
        
    def desenfileirar(self):
        aux = self.inicio
        if not self.vazia():
            if self.inicio != self.final:
                self.inicio = self.inicio.prox
                

            else:
                self.inicio = None
                self.final  = None
            info = aux.info
            del aux 
            return info
    
    def primeiro(self):
        if not self.vazia():
            return self.inicio.info
    
    def destruir(self):
        while not self.vazia():
            self.desenfileirar()

    def imprimir(self):
        aux = Fila()
        while not self.vazia():
            print(self.primeiro())
            aux.enfileirar(self.desenfileirar())
        
        while not aux.vazia():
            self.enfileirar(aux.desenfileirar())
    
    