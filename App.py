from lista_encadeada import Lista_encadeada

#Atividade 1
l1 = Lista_encadeada()

l1.inserir_inicio(3)
l1.inserir_inicio(2)
l1.inserir_inicio(1)

l1.imprimir()

print(f"menor: {l1.minimo()}")
print(f"Maior: {l1.maximo()}")
print(f"Soma dos elementos: {l1.sum()}")  
print(f"Quantidade de elementos: {l1.len()}")
print(f"Média dos elementos: {l1.avg()}")

#Atividade 2
l2 = Lista_encadeada()

l2.inserir_inicio(6)
l2.inserir_inicio(5)
l2.inserir_inicio(4)

l1.concatenar(l2)
l1.imprimir()