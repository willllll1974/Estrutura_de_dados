from nodo import Nodo

class Lista_encadeada():
    """
    Lista simplesmente encadeada
    """
    #cria a lista vazia 
    def __init__(self):
        print("Lista criado com sucesso!")
        self.cabeca = None
    
    def vazia(self):
        if self.cabeca != None:
            return False
        else:
            return True

    def inserir_inicio(self,info):
        """
        insere no início da lista
        """
        novo = Nodo(info)
        novo.prox = self.cabeca
        self.cabeca = novo
    
    def imprimir(self):
        """
        percorre e imprime
        """
        aux = self.cabeca
        while aux:
            print(aux.info)
            aux = aux.prox
        
    def remover_inicio(self):
        if not self.vazia():
            aux = self.cabeca
            self.cabeca = aux.prox
            del aux

    def inserir_final(self, info):
        """
        insere no final"""
        novo = Nodo(info)
        if not self.vazia():
            aux = self.cabeca
            while aux.prox:
                aux = aux.prox
            aux.prox = novo
        else:
            novo.prox = self.cabeca
            self.cabeca = novo

    def remover_final(self):
        #3 hipoteses
        #1ª: lista com mais de um elemento
        if not self.vazia():
            aux = self.cabeca
            ant = None
            #testo se tem mais de um elemento
            if aux.prox:
                while(aux.prox):
                    ant = aux
                    aux = aux.prox
                ant.prox = aux.prox
                del aux
           #2ª hipotese: lista só tem um elemento
            else:
                self.cabeca = aux.prox
                del aux

    #criar busca por elemento
    #criar inserção ordenada (meio)
    #criar remoção de elemento buscado (meio)
    #criar o esvaziar lista
    #criar o min (retorna o menor elemento)
    #criar o max (retorna o maior elemento)
    #criar o soma (retorna a soma dos elementos)
    #criar o tam (retorna a contagem dos elementos, tamanho)
    #criar o media (retorna a média dos elementos)

    
# 1- Buscar um elemento da lista
    def buscar(self, valor):
        """
        Retorna o Nodo se encontrar o valor, caso contrário retorna None
        """
        aux = self.cabeca
        while aux:
            if aux.info == valor:
                return aux
            aux = aux.prox
        return None

    # 2- Inserir de forma ordenada
    def inserir_ordenado(self, info):
        """
        Insere mantendo a ordem crescente (assume que a lista já está ordenada)
        """
        novo = Nodo(info)
        
        # Caso 1: Lista vazia ou elemento menor que a cabeça
        if self.vazia() or self.cabeca.info >= info:
            novo.prox = self.cabeca
            self.cabeca = novo
            return

        # Caso 2: Percorrer até achar a posição correta
        aux = self.cabeca
        while aux.prox and aux.prox.info < info:
            aux = aux.prox
        
        novo.prox = aux.prox
        aux.prox = novo

    # 3- Remover um elemento buscado
    def remover_elemento(self, valor):
        """
        Remove a primeira ocorrência do valor indicado
        """
        if self.vazia():
            return

        aux = self.cabeca
        ant = None

        # Caso o elemento esteja na cabeça
        if aux.info == valor:
            self.cabeca = aux.prox
            del aux
            return

        # Busca o elemento guardando o anterior
        while aux and aux.info != valor:
            ant = aux
            aux = aux.prox

        # Se encontrou, ajusta o ponteiro do anterior
        if aux:
            ant.prox = aux.prox
            del aux

    # 4- Esvaziar a lista
    def esvaziar(self):
        """
        Remove todos os elementos da lista
        """
        while not self.vazia():
            self.remover_inicio()
        print("A lista foi esvaziada.")

    def minimo(self):
        if not self.vazia():
            aux = self.cabeca
            menor = aux.info
            while aux:
                if aux.info < menor:
                    menor = aux.info
                aux = aux.prox
            return menor
        
    def maximo(self):
        if not self.vazia():
            aux = self.cabeca
            maior = aux.info
            while aux:
                if aux.info > maior:
                    maior = aux.info
                aux = aux.prox
            return maior

    def sum(self):
        if not self.vazia():
            aux = self.cabeca
            soma = 0
            while aux:
                soma = soma + aux.info
                aux = aux.prox
            return soma

    def len(self):
        if not self.vazia():
            aux = self.cabeca
            cont = 0
            while aux:
                aux = aux.prox
                cont = cont + 1
            return cont
    
    def avg(self):
        if not self.vazia():
            aux = self.cabeca
            soma = 0
            cont = 0
            while aux:
                soma = soma + aux.info
                aux = aux.prox
                cont = cont + 1
                avg = soma/cont
            return avg
    
    def concatenar(self,lista):
        aux = self.cabeca
        if not self.vazia(): 
            while aux.prox:
                aux = aux.prox
            aux.prox = lista.cabeca
                  

                

    

