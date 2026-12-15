import copy

from ratio_factor import compute_ratio_factor, compute_optimal_area_a
from calculate_gains import compute_initial_gains, update_gains_after_move


def compute_cutsize(nets, partition):
    return sum(
        1 for cells in nets.values()
        if (cells & partition['part_a']) and (cells & partition['part_b'])
    )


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

areas = {
    'a': 2,
    'b': 4,
    'c': 1,
    'd': 4,
    'e': 5
}


# el ratio factor no se mete
ratio_factor, _, _ = compute_ratio_factor(partition=partition, areas=areas)

optimal_area_a = compute_optimal_area_a(areas=areas, ratio_factor=ratio_factor)

values = list(areas.values())

area_v = sum(values)

area_max_v = max(values)

min_area_a = ratio_factor * area_v - area_max_v

max_area_a = ratio_factor * area_v + area_max_v

pass_num = 0

while True:

    # aqui van los pases

    pass_num += 1

    locked = set()

    gains = compute_initial_gains(nets=nets, partition=partition)

    current_area_a = sum(areas[c] for c in partition['part_a'])

    best_partition = copy.deepcopy(partition)
    max_cumulative_gain = 0.0
    cumulative_gain = 0.0

    while len(locked) < len(areas):
        # aqui se filtra los candidatos elegibles
        unlocked_gains = {cell: gain for cell, gain in gains.items() if cell not in locked}

        # aqui se sortea
        sorted_candidates = sorted(unlocked_gains.items(), key=lambda item: item[1], reverse=True)

        selected_cell = None
        selected_gain = None

        # este es lo mismo
        for cell, gain in sorted_candidates:

            if cell in partition['part_a']:
                new_area_a = current_area_a - areas[cell]
            else:
                new_area_a = current_area_a + areas[cell]

            # este es el hipotetica area nueva de particion A
            if min_area_a <= new_area_a <= max_area_a:
                # es la celula que se escogio
                selected_cell = cell
                selected_gain = gain
                current_area_a = new_area_a
                break

        if selected_cell is None:
            break

        gains = update_gains_after_move(selected_cell, nets=nets, partition=partition,
                                        gains=gains, locked=locked)

        cumulative_gain += selected_gain

        print(f"Moved cell: '{selected_cell}' (Gain: {selected_gain})")
        print(f"New partition: {partition}")
        print(f"New area_a: {current_area_a} (Bounds: [{min_area_a:.2f}, {max_area_a:.2f}])")
        print(f"Updated gains: {gains}")
        print(f"Fixed Cells: {locked}")

        if cumulative_gain > max_cumulative_gain:
            max_cumulative_gain = cumulative_gain
            best_partition = copy.deepcopy(partition)

    # este es el mejor gain
    print(best_partition)
    print(max_cumulative_gain)

    if max_cumulative_gain > 0.0:
        partition = copy.deepcopy(best_partition)
    else:
        partition = copy.deepcopy(best_partition)
        break


print(partition)
print(compute_cutsize(nets, partition))
