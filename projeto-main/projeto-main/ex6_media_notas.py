n = int(input("Quantidade: "))
soma = 0

for _ in range(n):
    soma += float(input("Nota: "))

print("Média:", soma / n)