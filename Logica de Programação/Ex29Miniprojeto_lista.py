"""
Irei fazer um mini projeto de recebimento de dados,
 limpeza e amostra dos dados limpo no terminal
Irei dividir o projeto em 3 etapas

1 - Coleta
2 - Exibição e formatada
3 - Limpeza (parte nova a ser estudada)
E se um dia usuario quiser cadastrar 2 ou 20 novos dados?
"""

# ETAPA 2 EXIBIÇÃO
lista_nome = []
lista_idade = []
for i in range(0, 5):
    nome = input("\nDigite seu nome: ")
    idade = input("\nDigite sua idade: ")
    float_idade = int(idade)
    lista_nome.append(nome)
    lista_idade.append(float_idade)

for indice in range(len(lista_nome)):
    print(f'\nSeu nome é: {lista_nome[indice]}')
    print(f'Sua idade é: {lista_idade[indice]}')
