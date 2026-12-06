"""
Lista em python
Tipo list - Mutável
suporta vários valores de qualquer tipo
conhecimentos reutilizáveis - índices e fatiamento
Métodos úteis:
 append - Adiciona um item ao final
 insert - Adiciona um item no índice escolhido
 pop - Remove do final ou do índice escolhido.
 del - apaga um índice
 clear - Limpa a lista
 extend - Estende a lista
 + - concatena listas
CREATE, READ, UPDATE, DELETE
criar,  ler,  update,  apagar = lista[i] (CRUD)
"""
#        0    1  2   3
lista = [10, 20, 30, 40]
lista.append("Cainã")
nome = lista.pop()
lista.append(1234)
del lista[-1]
# lista.clear()
lista.insert(0, 5)  # Adiciona no índece 0 o 5
print(lista)
