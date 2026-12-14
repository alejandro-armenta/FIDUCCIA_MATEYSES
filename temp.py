
def compute_initial_gains(nets, partition):
    """
    Calculates initial gains (FS - TE) for all cells in the circuit.

    :param nets: dict mapping net_name -> list/set of connected cells
    :param partition: dict mapping cell_name -> 'A' or 'B'
    :return: dict mapping cell_name -> initial integer gain
    """
    gains = {cell: 0 for cell in partition}

    for net, cells in nets.items():
        # Count how many cells on this net are in A vs B
        count_A = sum(1 for c in cells if partition[c] == 'A')
        count_B = sum(1 for c in cells if partition[c] == 'B')

        for cell in cells:
            side = partition[cell]
            from_count = count_A if side == 'A' else count_B
            to_count = count_B if side == 'A' else count_A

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
    from its current block to the opposite block, using the 4 FM critical net rules.
    """
    from_side = partition[moved_cell]
    to_side = 'B' if from_side == 'A' else 'A'

    # Lock the moved cell
    locked.add(moved_cell)

    # Find all nets connected to the moved cell
    connected_nets = [net for net, cells in nets.items() if moved_cell in cells]

    for net in connected_nets:
        cells = nets[net]

        # 1. Counts BEFORE the move (F, T)
        F = sum(1 for c in cells if partition[c] == from_side)
        T = sum(1 for c in cells if partition[c] == to_side)

        # Rule 1: If T(n) == 0 -> +1 to ALL free cells on net n
        if T == 0:
            for c in cells:
                if c not in locked:
                    gains[c] += 1

        # Rule 2: If T(n) == 1 -> -1 to the single free cell in To-block (T)
        elif T == 1:
            for c in cells:
                if c not in locked and partition[c] == to_side:
                    gains[c] -= 1

        # 2. Counts AFTER the move (F', T')
        F_prime = F - 1
        T_prime = T + 1

        # Rule 3: If F'(n) == 0 -> -1 to ALL free cells on net n
        if F_prime == 0:
            for c in cells:
                if c not in locked:
                    gains[c] -= 1

        # Rule 4: If F'(n) == 1 -> +1 to the single free cell left in From-block (F)
        elif F_prime == 1:
            for c in cells:
                if c not in locked and partition[c] == from_side:
                    gains[c] += 1

    # Finally, update the partition map for the moved cell
    partition[moved_cell] = to_side
    return gains


# ==========================================
# Test on our exact textbook example
# ==========================================
nets = {
    'N1': ['a', 'b'],
    'N2': ['a', 'b', 'c'],
    'N3': ['a', 'd'],
    'N4': ['a', 'e'],
    'N5': ['c', 'd']
}

partition = {'a': 'A', 'b': 'A', 'c': 'B', 'd': 'B', 'e': 'B'}
locked = set()

# Step 1: Initial gains (Δg1)
gains = compute_initial_gains(nets, partition)
print("Initial gains (Δg1):", gains)
# Output: {'a': 1, 'b': -1, 'c': 0, 'd': 0, 'e': 1}

# Step 2: Move cell 'a' from A -> B and update gains (Δg2)
gains = update_gains_after_move('a', nets, partition, gains, locked)
unlocked_gains = {c: g for c, g in gains.items() if c not in locked}
print("After moving 'a' (Δg2):", unlocked_gains)
# Output: {'b': 2, 'c': -1, 'd': -2, 'e': -1}
