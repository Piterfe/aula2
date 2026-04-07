n = int(input("Quantidade: "))
soma = 0
cont = 0

for _ in range(n):
    idade = int(input("Idade: "))
    if 25 < idade < 40:
        soma += idade
        cont += 1

if cont > 0:
    print("Média:", soma / cont)
else:
    print("Nenhum valor")
    