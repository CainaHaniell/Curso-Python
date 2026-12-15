lista = ['Maria', 'Luiz', 'Helena']
lista.append('Joao')

# o enumerate enumera cada item da lista
# E pode mudar quando ele começa = start=2
# lista_enumerada = enumerate(lista, lista=2)

# lista_enumerada = enumerate(lista)

for indice, valor in enumerate(lista):
    print(indice, valor)
