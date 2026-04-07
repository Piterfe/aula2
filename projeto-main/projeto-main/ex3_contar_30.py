contador = 0
for _ in range(100):
    idade = int(input("Idade: "))
    if idade == 30:
        contador += 1
print("Total:", contador)