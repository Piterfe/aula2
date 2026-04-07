num = int(input("Número: "))
fat = 1

for i in range(1, num + 1):
    fat *= i

print("Fatorial:", fat)