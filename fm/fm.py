from tree import tree
import numpy as np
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

# print(initial_partition['part_a'], initial_partition['part_b'])

my_tree = tree(initial_partition)

print(my_tree)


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


def check_balance_criterion(areas, area_a):

    area_v = 0.0

    area_max_v = 0.0

    values = list(areas.values())

    area_v = sum(values)

    area_max_v = max(values)

    min_area = ratio_factor * area_v - area_max_v

    max_area = ratio_factor * area_v + area_max_v

    # print(f"Balance criterion:\n\tAreaA = {area_a} > {min_area} and {area_a} < {max_area}",
    #   area_a > min_area and area_a < max_area)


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

# print(df)

max_ = df["GA"].max()

print(df[df["GA"] == max_])

# los dos movimientos son validos a o e

# recalcular el area de a
# recalcular el area de b

# tiene que haber tantas ramas como filas en la tabla

partition_a = {
    'part_a': {'b'},
    'part_b': {'a', 'c', 'd', 'e'}
}

my_tree.record_move(partition_a)

partition_b = {
    'part_a': {'a', 'b', 'e'},
    'part_b': {'c', 'd'}
}

my_tree.record_move(partition_b)

print(my_tree)

area_a = recalculate_area_a()

check_balance_criterion(areas, area_a)
