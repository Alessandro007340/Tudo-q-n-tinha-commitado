import math

def esfera(r):
    return 4 * math.pi * r ** 2

def cone(r, h):
    return math.pi * r * (r + math.sqrt(r ** 2 + h ** 2))

def cubo(a):
    return 6 * a ** 2

def prisma_regular(l, w, h):
    return 2 * (l * w + l * h + w * h)

def cilindro(r, h):
    return 2 * math.pi * r * (r + h)

def piramide_quadrada(a, h):
    return a ** 2 + 2 * a * math.sqrt((a / 2) ** 2 + h ** 2)