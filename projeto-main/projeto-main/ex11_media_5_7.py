n = int(input("Quantidade: "))
soma = 0
cont = 0

for _ in range(n):
    nota = float(input("Nota: "))
    if 5 < nota < 7:
        soma += nota
        cont += 1

if cont > 0:
    print("Média:", soma / cont)
else:
    print("Nenhum valor")
    