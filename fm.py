import matplotlib.pyplot as plt
import pandas as pd

import os
os.environ["QT_QPA_PLATFORM"] = "xcb"


def compute_initial_gains(nets, partition):

    # interseccion
    # esta haciendo una union entre el set de nets y el set de partition

    all_cells = partition['part_a'] | partition['part_b']

    gains_per_cell = {cell: 0.0 for cell in all_cells}

    A = list()
    B = list()
    C = list()
    D = list()

    nets_ = list(nets.keys())

    for net, cells in nets.items():

        A.append(cells & partition['part_a'])
        B.append(cells & partition['part_b'])
        C.append(len(cells & partition['part_a']))
        D.append(len(cells & partition['part_b']))

    df = pd.DataFrame({"A": A, "B": B, "len_A": C, "len_B": D}, index=nets_)
    df.index.name = "nets"
    df.columns.name = "partitions"

    # print(df)

    for net, cells in nets.items():

        for cell in cells:

            from_count = set()
            to_count = set()

            # aqui partes desde donde existe por eso nunca es zero from_count
            if cell in partition['part_a']:

                # pareciera que se esta moviendo de a a b

                from_count, to_count = df['len_A'][net], df['len_B'][net]

            else:
                # pareciera que se esta moviendo de b a a

                from_count, to_count = df['len_B'][net], df['len_A'][net]

            # from side significa que si yo moviera esta se removeria el cut
            # print(from_count, to_count)

            # from side removes this net from the cut if moving cell to the other side
            if from_count == 1 and to_count > 0:
                gains_per_cell[cell] += 1.0

            if to_count == 0:
                gains_per_cell[cell] -= 1.0

    # print(gains_per_cell)

    return gains_per_cell


def update_gains_after_move(moved_cell, nets, partition, gains, locked):

    if moved_cell in partition['part_a']:
        from_key, to_key = 'part_a', 'part_b'
    else:
        from_key, to_key = 'part_b', 'part_a'

    # esta es la particion original
    from_set = partition[from_key]
    to_set = partition[to_key]

    locked.add(moved_cell)

    nets_connected_to_moved_cell = list()

    for net, cells_connected_to_net in nets.items():
        if moved_cell in cells_connected_to_net:
            nets_connected_to_moved_cell.append(net)

    A = list()
    B = list()
    C = list()
    D = list()
    E = list()
    F = list()
    G = list()
    H = list()

    for i in nets_connected_to_moved_cell:

        cells_connected_to_net = nets[i]

        A.append(cells_connected_to_net & from_set)
        B.append(cells_connected_to_net & to_set)
        C.append(len(cells_connected_to_net & from_set))
        D.append(len(cells_connected_to_net & to_set))

        temp0 = (cells_connected_to_net & from_set) - {moved_cell}
        temp1 = (cells_connected_to_net & to_set) | {moved_cell}

        E.append(temp0)
        F.append(temp1)
        G.append(len(temp0))
        H.append(len(temp1))

    # es una tabla de transicion
    df = pd.DataFrame({f"OLD from part: {from_key}": A, f"OLD to part: {to_key}": B, "F": C, "T": D, f"NEW from part: {from_key}": E, f"NEW to part: {to_key}": F, "F'": G, "T'": H},
                      index=nets_connected_to_moved_cell)

    df.index.name = f"nets connected to {moved_cell}"
    df.columns.name = f"MOVEMENT a FROM PART ({from_key}) TO PART ({to_key})|||||||"

    ax = df.plot()

    plt.show()

    print(df)


nets = {
    'n1': {'a', 'b'},
    'n2': {'a', 'b', 'c'},
    'n3': {'a', 'd'},
    'n4': {'a', 'e'},
    'n5': {'c', 'd'}


}

partition = {
    'part_a': {'a', 'b'},
    'part_b': {'c', 'd', 'e'}
}

locked = set()

gains = compute_initial_gains(nets, partition)

print(gains)

gains = update_gains_after_move('a', nets, partition, gains, locked)
