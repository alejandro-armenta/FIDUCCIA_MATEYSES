from partition.fm.tree import tree, cluster_set
import numpy as np
import pandas as pd

# como moviste a tienes que analizar n1, n2, n3, n4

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

# you moved from A to B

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


def compute_optimal_area_a(areas, ratio_factor):

    values = list(areas.values())

    area_v = sum(values)

    optimal_area_a = ratio_factor * area_v

    return optimal_area_a


ratio_factor, area_a, area_b = compute_ratio_factor(initial_partition, areas)

optimal_area_a = compute_optimal_area_a(areas=areas, ratio_factor=ratio_factor)

# necesitas todo esto para crear hijos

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

# note you are here

max_ = df["GA"].max()

print(df[df["GA"] == max_])

partition_a = {
    'part_a': {'b'},
    'part_b': {'a', 'c', 'd', 'e'}
}

my_tree.add_node_to_current(partition_a)

partition_b = {
    'part_a': {'a', 'b', 'e'},
    'part_b': {'c', 'd'}
}

my_tree.add_node_to_current(partition_b)

my_tree.make_new_current(areas=areas, ratio_factor=ratio_factor, optimal_area_a=optimal_area_a)

print(my_tree)

locked_nodes = set()

locked_nodes.add('a')

print(locked_nodes)

current_partition = {
    'A': {'b'},
    'B': {'a', 'c', 'd', 'e'}
}

nets = {
    'n1': ['a', 'b'],
    'n2': ['a', 'b', 'c'],
    'n3': ['a', 'd'],
    'n4': ['a', 'e'],
    'n5': ['c', 'd']
}


fs_a = 1
fs_b = 2
fs_c = 0
fs_d = 0
fs_e = 0

FS = np.array([[fs_a], [fs_b], [fs_c], [fs_d], [fs_e]])

te_a = 2
te_b = 0
te_c = 1
te_d = 2
te_e = 1

TE = np.array([[te_a], [te_b], [te_c], [te_d], [te_e]])

df = pd.DataFrame({"FS": FS.squeeze(-1), "TE": TE.squeeze(-1)}, index=list(areas.keys()))
df.index.name = "Cells"
df.columns.name = "Properties"

df["GA"] = df["FS"] - df["TE"]

print(df)

max_ = df["GA"].max()

print(df[df["GA"] == max_])

df.drop('b', inplace=True)
df.drop('a', inplace=True)

print(df)


partition_a = {
    'part_a': {},
    'part_b': {'b', 'a', 'c', 'd', 'e'}
}

my_cluster = cluster_set(partition_a['part_a'], partition_a['part_b'])

is_valid, area_a = my_cluster.recalculate_area_A(areas, ratio_factor)

print(is_valid, area_a)

if not is_valid:
    pass
