import math

a = int(input("A: "))
b = int(input("B: "))
c = int(input("C: "))

delta = b**2 - 4*a*c

if delta < 0:
    print("Não existe valores reais")
else:
    x1 = (-b + math.sqrt(delta)) / (2*a)
    x2 = (-b - math.sqrt(delta)) / (2*a)

    print("x1:", x1)
    print("x2:", x2)