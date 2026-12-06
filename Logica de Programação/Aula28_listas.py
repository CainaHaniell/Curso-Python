"""
Lista em python
Tipo list - Mutável
suporta vários valores de qualquer tipo
conhecimentos reutilizáveis - índices e fatiamento
Métodos úteis: append, insert, pop, del, clear, extend, +
CREATE, READ, UPDATE, DELETE
criar,  ler,  update,  apagar = lista[i] (CRUD)
"""
#     +01234
#     -54321
# string = 'ABCDE'  # 5 caracteres(len)
# lista = [19800, "Salário", "Profissão",
#          "Programador", "Nome", "Cainã Nogueira"]
# print(lista[-6])

lista = [10, 20, 30, 40]
# lista[2] = 300
# del lista[2]
# print(lista)
# print(lista[2])
lista.append(50)
delet_valor = lista.pop()  # DELETA O ULTIMO ITEM DA LISTA
lista.append(60)  # ADICIONA
print(lista)
print(lista, "Foi removido o ", delet_valor)
