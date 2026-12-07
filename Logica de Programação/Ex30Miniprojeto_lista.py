"""
Irei fazer um mini projeto de recebimento de dados,
 limpeza e amostra dos dados limpo no terminal
Irei dividir o projeto em 3 etapas

1 - Coleta
2 - Exibição e formatada
3 - Limpeza (parte nova a ser estudada)
E se um dia usuario quiser cadastrar 2 ou 20 novos dados?
"""

# ETAPA 3 LIMPEZA DE DADOS INDEVIDO.
lista_nome = []
lista_idade = []
nomes_válidos = []
idades_validas = []
for i in range(0, 3):
    nome = input("\nDigite seu nome: ")
    idade = input("\nDigite sua idade: ")
    lista_nome.append(nome)
    lista_idade.append(idade)

for indice in range(len(lista_idade)):
    if lista_idade[indice].isdigit():
        idades_validas.append(lista_idade[indice])
        nomes_válidos.append(lista_nome[indice])

    else:
        print("Inválido")

for indice in range(len(nomes_válidos)):
    print(f'\nSeu nome é: {nomes_válidos[indice]}')
    print(f'Sua idade é: {idades_validas[indice]}')
