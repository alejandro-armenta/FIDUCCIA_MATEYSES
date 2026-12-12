from my_fm import fm

nets = {
    'n1': ['a', 'b'],
    'n2': ['a', 'b', 'c'],
    'n3': ['a', 'd'],
    'n4': ['a', 'e'],
    'n5': ['c', 'd']
}

areas = {
    'a': 2,
    'b': 4,
    'c': 1,
    'd': 4,
    'e': 5
}

ratio_factor = 0.375

initial_partition = {
    'part_a': {'a', 'b'},
    'part_b': {'c', 'd', 'e'}
}

a = fm(nets, areas, initial_partition, ratio_factor)

# print(a.nets)
