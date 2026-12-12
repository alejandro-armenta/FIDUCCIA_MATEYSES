import numpy as np
from my_fm import fm
import pandas as pd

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

initial_partition = {
    'part_a': {'a', 'b'},
    'part_b': {'c', 'd', 'e'}
}

print(initial_partition['part_a'], initial_partition['part_b'])


def compute_ratio_factor(partition, areas):

    area_a = 0.0
    for c in partition['part_a']:
        area_a += areas[c]

    area_b = 0.0
    for c in partition['part_b']:
        area_b += areas[c]

    ratio_factor = area_a / (area_a + area_b)

    return ratio_factor, area_a, area_b


ratio_factor, area_a, area_b = compute_ratio_factor(initial_partition, areas)

print("ratio factor", ratio_factor)

area_v = 0.0

area_max_v = 0.0

values = list(areas.values())

area_v = sum(values)

area_max_v = max(values)

min_area = ratio_factor * area_v - area_max_v

max_area = ratio_factor * area_v + area_max_v

print(f"Balance criterion:\n\tAreaA = {area_a} > {min_area} and {area_a} < {max_area}",
      area_a > min_area and area_a < max_area)


fs_a = 2
fs_b = 0
fs_c = 1
fs_d = 1
fs_e = 1

FS = np.array([[fs_a], [fs_b], [fs_c], [fs_d], [fs_e]])

te_a = 1
te_b = 1
te_c = 1
te_d = 1
te_e = 0


TE = np.array([[te_a], [te_b], [te_c], [te_d], [te_e]])

df = pd.DataFrame({"FS": FS.squeeze(-1), "TE": TE.squeeze(-1)}, index=list(areas.keys()))

df.index.name = "Cells"
df.columns.name = "Properties"

df["GA"] = df["FS"] - df["TE"]

print(df)

# los dos movimientos son validos a o e
