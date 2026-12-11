from fm_temp import fm

# es un diccionario de listas
# estos son los edges tripartita
nets = {
    'n1': ['a', 'b', 'e'],
    'n2': ['a', 'f'],
    'n3': ['b', 'c'],
    'n4': ['c', 'd', 'g'],
    'n5': ['d', 'h'],
    'n6': ['e', 'h'],
    'n7': ['g', 'h']
}

solver = fm(nets=nets)

cut, a, b = solver.loop()

print(cut, a, b)
