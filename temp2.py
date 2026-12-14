def compute_initial_gains(nets, partition):
    """
    Calculates initial gains (FS - TE) using a partition structured as:
    {'part_a': set(...), 'part_b': set(...)}
    """
    all_cells = partition['part_a'] | partition['part_b']
    gains = {cell: 0 for cell in all_cells}

    for net, cells in nets.items():
        net_cells = set(cells)
        count_A = len(net_cells & partition['part_a'])
        count_B = len(net_cells & partition['part_b'])

        for cell in net_cells:
            if cell in partition['part_a']:
                from_count, to_count = count_A, count_B
            else:
                from_count, to_count = count_B, count_A

            # FS (From Side): cell is the ONLY one on its current side (and net is cut)
            if from_count == 1 and to_count > 0:
                gains[cell] += 1

            # TE (To Empty): ALL connected cells are on the cell's current side (net is uncut)
            if to_count == 0:
                gains[cell] -= 1

    return gains


def update_gains_after_move(moved_cell, nets, partition, gains, locked):
    """
    Incrementally updates gains of unlocked cells after `moved_cell` moves
    between 'part_a' and 'part_b', updating the partition sets in place.
    """
    if moved_cell in partition['part_a']:
        from_key, to_key = 'part_a', 'part_b'
    else:
        from_key, to_key = 'part_b', 'part_a'

    from_set = partition[from_key]
    to_set = partition[to_key]

    # Lock the moved cell
    locked.add(moved_cell)

    # Find all nets connected to the moved cell
    connected_nets = [net for net, cells in nets.items() if moved_cell in cells]

    for net in connected_nets:
        net_cells = set(nets[net])

        # 1. Counts BEFORE the move (F, T)
        F = len(net_cells & from_set)
        T = len(net_cells & to_set)

        # Rule 1: If T(n) == 0 -> +1 to ALL free cells on net n
        if T == 0:
            for c in net_cells:
                if c not in locked:
                    gains[c] += 1

        # Rule 2: If T(n) == 1 -> -1 to the single free cell in To-block (T)
        elif T == 1:
            for c in net_cells & to_set:
                if c not in locked:
                    gains[c] -= 1

        # 2. Counts AFTER the move (F', T')
        F_prime = F - 1
        T_prime = T + 1

        # Rule 3: If F'(n) == 0 -> -1 to ALL free cells on net n
        if F_prime == 0:
            for c in net_cells:
                if c not in locked:
                    gains[c] -= 1

        # Rule 4: If F'(n) == 1 -> +1 to the single free cell left in From-block (F)
        elif F_prime == 1:
            for c in net_cells & from_set:
                if c not in locked:
                    gains[c] += 1

    # Move the cell between the sets in `partition`
    from_set.remove(moved_cell)
    to_set.add(moved_cell)

    return gains


# ==========================================
# Test with your exact initial_partition
# ==========================================
nets = {
    'N1': ['a', 'b'],
    'N2': ['a', 'b', 'c'],
    'N3': ['a', 'd'],
    'N4': ['a', 'e'],
    'N5': ['c', 'd']
}

initial_partition = {
    'part_a': {'a', 'b'},
    'part_b': {'c', 'd', 'e'}
}

locked = set()

# Step 1: Initial gains (Δg1)
gains = compute_initial_gains(nets, initial_partition)
print("Initial gains (Δg1):", gains)
# Output: {'a': 1, 'b': -1, 'c': 0, 'd': 0, 'e': 1}

# Step 2: Move cell 'a' from part_a -> part_b and update gains (Δg2)
gains = update_gains_after_move('a', nets, initial_partition, gains, locked)
unlocked_gains = {c: g for c, g in gains.items() if c not in locked}
print("After moving 'a' (Δg2):", unlocked_gains)
print("Updated partition:", initial_partition)
# Output:
# After moving 'a' (Δg2): {'b': 2, 'c': -1, 'd': -2, 'e': -1}
# Updated partition: {'part_a': {'b'}, 'part_b': {'a', 'c', 'd', 'e'}}
