"""
Faça uma lista de comprar com listas
O usuário deve ter a possibilidade de
inserir, apagar e listar valores de sua lista
Não permita que o programa quebre com
erros de índices inexistentes na lista
"""
import os

lista_valor = []
while True:
    print("Selecione uma opção")
    opcao = input("[i]nserir [a]pagar [l]istar [S]air : ").lower()

    if opcao == 'i':

        os.system("cls")
        valor = input('Valor: ')
        lista_valor.append(valor)
        print(valor)

    elif opcao == 'a':
        os.system("cls")
        indice = input("Escolha um índice para apagar: ")

        indice_valor = int(indice)

        try:
            del lista_valor[indice]
        except ValueError:
            print('Digite apenas inteiros.')
        except TypeError:
            print('Indice não está na lista\n')
    elif opcao == 'l':
        os.system("cls")
        if len(lista_valor) == 0:
            print("Nada para listar")

        for indice, valor in enumerate(lista_valor):
            print(indice, valor)
        print('\n')
    elif opcao == 's':
        os.system("cls")
        print('Sindo...')
        break
    else:
        os.system("cls")
        print("Opção inválida")
