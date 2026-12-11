nets = {
    'n1': ['a', 'b', 'e'],
    'n2': ['a', 'f'],
    'n3': ['b', 'c'],
    'n4': ['c', 'd', 'g'],
    'n5': ['d', 'h'],
    'n6': ['e', 'f'],
    'n7': ['g', 'h'],
}
weights = {'a': 2, 'b': 1, 'c': 1, 'd': 2, 'e': 1, 'f': 1, 'g': 1, 'h': 1}

solver = fm(nets, cell_weights=weights, balance_ratio=0.5, tolerance=0.1)
cut, part_a, part_b = solver.loop(initial_a={'a', 'b', 'c', 'd'}, initial_b={'e', 'f', 'g', 'h'})
print(f"Final Cut: {cut}, A: {part_a}, B: {part_b}")
