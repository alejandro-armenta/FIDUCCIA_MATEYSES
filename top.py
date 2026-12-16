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
    best_area_diff = abs(current_area_a - optimal_area_a)
    max_cumulative_gain = 0.0
    cumulative_gain = 0.0

    print("Pass num:", pass_num)

    while len(locked) < len(areas):
        # aqui se filtra los candidatos elegibles
        unlocked_gains = {cell: gain for cell, gain in gains.items() if cell not in locked}

        def candidate_sorted_key(item):

            # este es el primer diferenciador
            cell, gain = item

            # este es el segundo diferenciador
            # si tu movieras esta celula como quedaria area_a despues del movimiento el que queda el mas cerca a 6 gana
            if cell in partition['part_a']:
                area_a = current_area_a - areas[cell]
            else:
                area_a = current_area_a + areas[cell]

            area_diff = abs(area_a - optimal_area_a)

            return (-gain, area_diff)

        # aqui se sortea
        sorted_candidates = sorted(unlocked_gains.items(), key=candidate_sorted_key)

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
        current_area_diff = abs(current_area_a - optimal_area_a)

        # actualiza si hay mayor ganancia acumulada, o empate positivo con mejor balance de area
        if (cumulative_gain > max_cumulative_gain or
                (cumulative_gain == max_cumulative_gain and max_cumulative_gain > 0.0 and current_area_diff < best_area_diff)):

            print("max cumulative gain achieved")

            max_cumulative_gain = cumulative_gain
            best_area_diff = current_area_diff
            best_partition = copy.deepcopy(partition)

    print("Max cumulative gain:", max_cumulative_gain)
    print("Best Partition:", best_partition)

    partition = copy.deepcopy(best_partition)
    if max_cumulative_gain <= 0.0:
        break


print(partition)
print(compute_cutsize(nets, partition))
