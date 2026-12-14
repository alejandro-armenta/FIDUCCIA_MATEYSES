import os
# 1. Must be set BEFORE importing matplotlib
os.environ["QT_QPA_PLATFORM"] = "xcb"

import matplotlib.pyplot as plt
import pandas as pd


def compute_initial_gains(nets, partition):
    all_cells = partition['part_a'] | partition['part_b']
    gains_per_cell = {cell: 0.0 for cell in all_cells}

    A, B, C, D = [], [], [], []
    nets_ = list(nets.keys())

    for net, cells in nets.items():
        A.append(cells & partition['part_a'])
        B.append(cells & partition['part_b'])
        C.append(len(cells & partition['part_a']))
        D.append(len(cells & partition['part_b']))

    df = pd.DataFrame({"A": A, "B": B, "len_A": C, "len_B": D}, index=nets_)

    for net, cells in nets.items():
        for cell in cells:
            if cell in partition['part_a']:
                from_count, to_count = df['len_A'][net], df['len_B'][net]
            else:
                from_count, to_count = df['len_B'][net], df['len_A'][net]

            if from_count == 1 and to_count > 0:
                gains_per_cell[cell] += 1.0

            if to_count == 0:
                gains_per_cell[cell] -= 1.0

    return gains_per_cell


def update_gains_after_move(moved_cell, nets, partition, gains, locked):
    if moved_cell in partition['part_a']:
        from_key, to_key = 'part_a', 'part_b'
    else:
        from_key, to_key = 'part_b', 'part_a'

    from_set = partition[from_key]
    to_set = partition[to_key]

    locked.add(moved_cell)

    nets_connected_to_moved_cell = [
        net for net, cells in nets.items() if moved_cell in cells
    ]

    A, B, C, D, E, F, G, H = [], [], [], [], [], [], [], []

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

    # Transition table DataFrame
    df = pd.DataFrame(
        {
            f"OLD from\n({from_key})": A,
            f"OLD to\n({to_key})": B,
            "F": C,
            "T": D,
            f"NEW from\n({from_key})": E,
            f"NEW to\n({to_key})": F,
            "F'": G,
            "T'": H,
        },
        index=nets_connected_to_moved_cell,
    )

    df.index.name = f"nets ({moved_cell})"

    # 2. Convert sets to clean strings (e.g., set() -> '∅') for visual display
    display_df = df.map(
        lambda x: "∅" if isinstance(x, set) and len(x) == 0 else str(x)
    )

    # 3. Render DataFrame as a visual Matplotlib table
    fig, ax = plt.subplots(figsize=(11, 3.5))
    ax.axis("off")

    ax.set_title(
        f"MOVEMENT '{moved_cell}' FROM PART ({from_key}) TO PART ({to_key})",
        fontsize=12,
        fontweight="bold",
        pad=15,
    )

    table = ax.table(
        cellText=display_df.values,
        colLabels=display_df.columns,
        rowLabels=display_df.index,
        loc="center",
        cellLoc="center",
        rowLoc="center",
    )

    # Adjust font size and row height
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 1.8)

    # Style header cells
    for (row, col), cell in table.get_celld().items():
        if row == 0 or col == -1:
            cell.set_text_props(weight="bold")
            cell.set_facecolor("#e6ecf5")

    plt.tight_layout()
    plt.show()

    print(df)
    return gains


nets = {
    'n1': {'a', 'b'},
    'n2': {'a', 'b', 'c'},
    'n3': {'a', 'd'},
    'n4': {'a', 'e'},
    'n5': {'c', 'd'},
}

partition = {
    'part_a': {'a', 'b'},
    'part_b': {'c', 'd', 'e'},
}

locked = set()
gains = compute_initial_gains(nets, partition)
print(gains)

gains = update_gains_after_move('a', nets, partition, gains, locked)
