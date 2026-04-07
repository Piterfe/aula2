# igual ao ex4
n = int(input("Quantidade: "))
soma = 0

for _ in range(n):
    nota = float(input("Nota: "))
    if nota >= 5:
        soma += nota

print("Soma:", soma)