from sequence2floorplan_ import pack_sequence_pairs

s_plus = ['a', 'c', 'd', 'b', 'e']
s_minus = ['c', 'd', 'a', 'e', 'b']

# print(s_plus)
# print(s_minus)

dimensions = {
    'a': (8, 4),
    'b': (4, 3),
    'c': (4, 5),
    'd': (4, 5),
    'e': (4, 6)
}

packed_blocks, width, height = pack_sequence_pairs(s_plus, s_minus, dimensions)
