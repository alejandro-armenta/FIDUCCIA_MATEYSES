import pandas as pd
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import os

# Must be set BEFORE importing matplotlib to avoid the Wayland plugin error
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

    AList = list()
    BList = list()
    CList = list()
    DList = list()
    EList = list()
    FList = list()
    GList = list()
    HList = list()

    for net in nets_connected_to_moved_cell:

        cells_connected_to_net = nets[net]

        AList.append(cells_connected_to_net & from_set)
        BList.append(cells_connected_to_net & to_set)
        CList.append(len(cells_connected_to_net & from_set))
        DList.append(len(cells_connected_to_net & to_set))

        temp0 = (cells_connected_to_net & from_set) - {moved_cell}
        temp1 = (cells_connected_to_net & to_set) | {moved_cell}

        EList.append(temp0)
        FList.append(temp1)
        GList.append(len(temp0))
        HList.append(len(temp1))

    # es una tabla de transicion
    df = pd.DataFrame({f"from": AList, f"to": BList, "F": CList, "T": DList, f"NEW from part: {from_key}": EList, f"NEW to part: {to_key}": FList, "F'": GList, "T'": HList},
                      index=nets_connected_to_moved_cell)

    df.index.name = f"nets connected to {moved_cell}"
    df.columns.name = f"MOVEMENT {moved_cell} FROM PART ({from_key}) TO PART ({to_key})|||||||"

    fig, ax = plt.subplots(figsize=(11, 3.5))
    ax.axis("off")
    ax.set_title(
        f"MOVEMENT {moved_cell} FROM PART ({from_key}) TO PART ({to_key})",
        fontsize=12,
        fontweight="bold",
        pad=15,
    )

    sub_headers = [
        f"from ({from_key})", f"to ({to_key})", "F", "T",
        f"from ({from_key})", f"to ({to_key})", "F'", "T'"
    ]

    # Leave Row 0 text blank in the table so we can center the group labels mathematically
    group_row = [""] * 8
    cell_data = [group_row, sub_headers] + df.values.tolist()
    row_labels = ["", ""] + list(df.index)

    table = ax.table(
        cellText=cell_data,
        rowLabels=row_labels,
        loc="center",
        cellLoc="center",
        rowLoc="center",
    )

    table.auto_set_font_size(False)
    table.set_fontsize(10)

    # Proportional column widths
    col_widths = [0.16, 0.16, 0.05, 0.05, 0.16, 0.16, 0.05, 0.05]
    for (row, col), cell in table.get_celld().items():
        if col >= 0:
            cell.set_width(col_widths[col])
        else:
            cell.set_width(0.06)

    # Color palette
    old_group_color = "#9ec5fe"   # Darker blue banner
    old_header_color = "#cfe2ff"   # Medium blue sub-header
    old_cell_color = "#eef5ff"   # Light blue data rows

    new_group_color = "#a3cfbb"   # Darker green banner
    new_header_color = "#d1e7dd"   # Medium green sub-header
    new_cell_color = "#effaf3"   # Light green data rows

    index_color = "#e9ecef"   # Neutral gray index

    for (row, col), cell in table.get_celld().items():
        if row in (0, 1):
            cell.set_height(0.14)
            cell.set_text_props(weight="bold")
        else:
            cell.set_height(0.12)

        # Hide empty top-left corner cells above row index
        if col == -1 and row in (0, 1):
            cell.visible_edges = ""
            cell.set_facecolor("none")
            continue

        # Row index column (n1..n4)
        if col == -1:
            cell.set_text_props(weight="bold")
            cell.set_facecolor(index_color)
            continue

        # OLD STATE columns (0..3)
        if 0 <= col <= 3:
            if row == 0:
                cell.set_facecolor(old_group_color)
                cell.set_edgecolor(old_group_color)
            elif row == 1:
                cell.set_facecolor(old_header_color)
            else:
                cell.set_facecolor(old_cell_color)

        # NEW STATE columns (4..7)
        elif 4 <= col <= 7:
            if row == 0:
                cell.set_facecolor(new_group_color)
                cell.set_edgecolor(new_group_color)
            elif row == 1:
                cell.set_facecolor(new_header_color)
            else:
                cell.set_facecolor(new_cell_color)

    # Draw crisp outer borders and center the group titles across each 4-column span
    fig.canvas.draw()
    cells = table.get_celld()

    groups = [
        (0, 3, "OLD STATE"),
        (4, 7, "NEW STATE"),
    ]

    for start_col, end_col, label in groups:
        left_cell = cells[(0, start_col)]
        right_cell = cells[(0, end_col)]

        x = left_cell.get_x()
        y = left_cell.get_y()
        width = (right_cell.get_x() + right_cell.get_width()) - x
        height = left_cell.get_height()

        border = patches.Rectangle(
            (x, y), width, height,
            fill=False, edgecolor="black", linewidth=1.0,
            transform=ax.transAxes, zorder=5
        )
        ax.add_patch(border)

        ax.text(
            x + width / 2, y + height / 2, label,
            ha="center", va="center",
            fontsize=10.5, fontweight="bold",
            transform=ax.transAxes, zorder=6
        )

    plt.tight_layout()
    plt.savefig("image.png")

    for net in nets_connected_to_moved_cell:

        cells_connected_to_net = nets[net]

        row = df.loc[net]

        T = row['T']
        Fprime = row["F'"]
        from_ = row['from']
        to_ = row['to']

        if T == 0:
            for c in cells_connected_to_net:
                if c not in locked:
                    gains[c] += 1

        elif T == 1:
            for c in to_:
                if c not in locked:
                    gains[c] -= 1

        if Fprime == 0:

            for c in cells_connected_to_net:
                if c not in locked:
                    gains[c] -= 1

        elif Fprime == 1:
            for c in from_:
                if c not in locked:
                    gains[c] += 1

    return gains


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

print(gains)
