#calculamos potencia al cuadrado con exponente x def

def potencia(x):
    cuadrado=lambda expo=2: x**expo
    return cuadrado
print(potencia(8))
