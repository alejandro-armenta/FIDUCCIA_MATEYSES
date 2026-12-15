from ratio_factor import compute_ratio_factor, compute_optimal_area_a
from calculate_gains import compute_initial_gains, update_gains_after_move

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

locked = set()

ratio_factor, area_a, area_b = compute_ratio_factor(partition=partition, areas=areas)

optimal_area_a = compute_optimal_area_a(areas=areas, ratio_factor=ratio_factor)

gains = compute_initial_gains(nets=nets, partition=partition)

values = list(areas.values())

area_v = sum(values)

area_max_v = max(values)

min_area_a = ratio_factor * area_v - area_max_v

max_area_a = ratio_factor * area_v + area_max_v

while True:

    # aqui se filtra los candidatos elegibles
    unlocked_gains = {cell: gain for cell, gain in gains.items() if cell not in locked}

    # aqui se sortea
    sorted_candidates = sorted(unlocked_gains.items(), key=lambda item: item[1], reverse=True)

    selected_cell = None
    selected_gain = None

    # escoge la mayor que sea valida
    for cell, gain in sorted_candidates:

        if cell in partition['part_a']:
            new_area_a = area_a - areas[cell]
        else:
            new_area_a = area_a + areas[cell]

        # este es el hipotetica area nueva de particion A
        if min_area_a <= new_area_a <= max_area_a:
            selected_cell = cell
            selected_gain = gain
            area_a = new_area_a
            break

    if selected_cell is not None:

        gains = update_gains_after_move(selected_cell, nets=nets, partition=partition,
                                        gains=gains, locked=locked)

        print(f"Moved cell: '{selected_cell}' (Gain: {selected_gain})")
        print(f"New partition: {partition}")
        print(f"New area_a: {area_a} (Bounds: [{min_area_a:.2f}, {max_area_a:.2f}])")
        print(f"Updated gains: {gains}")
        print(f"Fixed Cells: {locked}")

    else:
        print("no valid move satisfies the balance criterion.")
        break


# esta perfecto
