lista = ['Carro,', "Caminhão", 'Caminhonete', 'Moto']
lista.insert(2, 'Bicicleta')
lista.append("Ciclo motor")
del lista[2]
del lista[-1]
for veiculos in lista:  # Fiz um for só para mostrar só os dados(veiculos)
    print(veiculos)
