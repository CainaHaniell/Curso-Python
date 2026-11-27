# for n in range(10, 0, -1):
#     print(n)

# soma = 0
# for n in range(1, 11):
#     soma += 1
# print(f"A soma total é: {soma} e estou na {n} vez")


# frutas = "banana"

# for n in frutas:
#     print(n)

# numeros = [4, 2, 6, 8, 0, 5, 6, 8, 1, 2]

# for n in numeros:
#     if n % 2 != 0:
#         continue
#     print(f"O número  {n} é par")


# for n in range(1, 11):
#     print(n)
# print("Contagem finalizada!")
# soma = 0
# num = int(input("Digite um número: "))
# for numeros in range(1, num + 1):
#     print(numeros)
#     soma += numeros
# print(f"A soma dos números é: {soma}")

num = int(input("Digite o número da tabuada: "))
for tabuada in range(1, 11):
    print(f"{num} x {tabuada} = {num * tabuada}")
