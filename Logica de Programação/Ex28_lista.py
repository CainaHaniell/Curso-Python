"""
Irei fazer um mini projeto de recebimento de dados,
 limpeza e amostra dos dados limpo no terminal
Irei dividir o projeto em 3 etapas

1 - Coleta
2 - Exibição e formatada
3 - Limpeza (parte nova a ser estudada)
E se um dia usuario quiser cadastrar 2 ou 20 novos dados?
"""

# ETAPA 1 COLETA
lista_nome = []
lista_idade = []
for i in range(0, 5):
    nome = input("\nDigite seu nome: ")
    idade = int(input("\nDigite sua idade: "))
    lista_nome.append(nome)
    lista_idade.append(idade)


print(lista_nome)
print(lista_idade)
