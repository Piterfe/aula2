a = float(input("A: "))
b = float(input("B: "))
c = float(input("C: "))

l = sorted([a, b, c])

if l[2]**2 == l[0]**2 + l[1]**2:
    print("Retângulo")
else:
    print("Não é")