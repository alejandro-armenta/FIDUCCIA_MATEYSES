import pandas as pd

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

    print(df)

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
            print(from_count, to_count)

            # from side removes this net from the cut if moving cell to the other side
            if from_count == 1 and to_count > 0:
                gains_per_cell[cell] += 1.0

            if to_count == 0:
                gains_per_cell[cell] -= 1.0

    # print(gains_per_cell)

    return gains_per_cell


def update_gains_after_move(moved_cell, nets, partition, gains, locked):
    pass


# aqui no
gains = compute_initial_gains(nets, partition)

print(gains)

# aqui modifica la particion es un puntero
gains = update_gains_after_move('a', nets, partition, gains, locked)

# aqui puedes imprimir la particion modificada
