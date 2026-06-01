from nodo import Nodo

class Pilha():
    """
    Implementação de pilha usando lista encadeada
    """
    def __init__(self):    
        self.topo = None

    def vazia(self):
        return self.topo == None

    def push(self, info):
        novo = Nodo(info)
        novo.prox = self.topo
        self.topo = novo
    
    def pop(self):
        if not self.vazia():
            aux = self.topo
            self.topo = self.topo.prox
            info = aux.info
            del aux
            return info
    
    def top(self,info):
        if not self.vazia():
            return self.topo.info
        
    def imprimir(self):
        if not self.vazia():
            aux = Pilha()
            while not self.vazia():
                print (self.top())
                aux.push(self.pop())
            
            while not aux.vazia():
                self.push(aux.pop())
    