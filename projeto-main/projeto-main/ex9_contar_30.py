n = int(input("Quantidade: "))
contador = 0

for _ in range(n):
    idade = int(input("Idade: "))
    if idade == 30:
        contador += 1

print("Total:", contador)
