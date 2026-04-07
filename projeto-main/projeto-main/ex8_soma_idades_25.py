n = int(input("Quantidade: "))
soma = 0

for _ in range(n):
    idade = int(input("Idade: "))
    if idade > 25:
        soma += idade

print("Soma:", soma)