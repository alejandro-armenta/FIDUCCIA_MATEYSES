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


def compute_cutsize(nets, partition):
    return sum(
        1 for cells in nets.values()
        if (cells & partition['part_a']) and (cells & partition['part_b'])
    )


# Precompute static area bounds
ratio_factor, area_a, area_b = compute_ratio_factor(partition=partition, areas=areas)
optimal_area_a = compute_optimal_area_a(areas=areas, ratio_factor=ratio_factor)

values = list(areas.values())
area_v = sum(values)
area_max_v = max(values)

min_area_a = ratio_factor * area_v - area_max_v
max_area_a = ratio_factor * area_v + area_max_v

print(f"Initial cutsize: {compute_cutsize(nets, partition)}")
print(f"Initial partition: {partition}")
print(
    f"Area A: {area_a} | Optimal: {optimal_area_a:.2f} | Bounds: [{min_area_a:.2f}, {max_area_a:.2f}]\n")

pass_num = 0

while True:
    pass_num += 1
    locked = set()
    gains = compute_initial_gains(nets=nets, partition=partition)

    # Track current area and best state within this pass
    current_area_a = sum(areas[c] for c in partition['part_a'])
    best_partition = {k: set(v) for k, v in partition.items()}
    cumulative_gain = 0
    max_cumulative_gain = 0

    print(f"--- Pass {pass_num} ---")

    # Inner loop: move and lock cells one by one
    while len(locked) < len(areas):
        unlocked_gains = {cell: gain for cell, gain in gains.items() if cell not in locked}

        # Sort by highest gain first; break ties by closeness to optimal_area_a
        # este es el unico que esta cambiado
        sorted_candidates = sorted(
            unlocked_gains.items(),
            key=lambda item: (
                -item[1],
                abs(
                    (current_area_a - areas[item[0]] if item[0] in partition['part_a']
                     else current_area_a + areas[item[0]]) - optimal_area_a
                )
            )
        )

        selected_cell = None
        selected_gain = None

        for cell, gain in sorted_candidates:
            new_area_a = (
                current_area_a - areas[cell]
                if cell in partition['part_a']
                else current_area_a + areas[cell]
            )
            if min_area_a <= new_area_a <= max_area_a:
                selected_cell = cell
                selected_gain = gain
                current_area_a = new_area_a
                break

        # Stop pass early if no unlocked cell satisfies area bounds
        if selected_cell is None:
            break

        gains = update_gains_after_move(
            selected_cell, nets=nets, partition=partition,
            gains=gains, locked=locked
        )

        cumulative_gain += selected_gain
        print(
            f"  Move '{selected_cell}' | Gain: {selected_gain:+.0f} | "
            f"Cumulative Gain: {cumulative_gain:+.0f} | Area A: {current_area_a}"
        )

        # Snapshot partition whenever a new peak cumulative gain is reached
        if cumulative_gain > max_cumulative_gain:
            max_cumulative_gain = cumulative_gain
            best_partition = {k: set(v) for k, v in partition.items()}

    
    # End-of-pass rollback to best prefix of moves
    if max_cumulative_gain > 0:
        partition = {k: set(v) for k, v in best_partition.items()}
        print(
            f"Pass {pass_num} accepted (Max Cumulative Gain: +{max_cumulative_gain:.0f}, "
            f"Cutsize: {compute_cutsize(nets, partition)})\n"
        )
    else:
        # Roll back any negative/zero net moves from the final pass and terminate
        partition = {k: set(v) for k, v in best_partition.items()}
        print(f"Pass {pass_num} yielded no improvement. Stopping.\n")
        break

final_area_a = sum(areas[c] for c in partition['part_a'])
final_area_b = sum(areas[c] for c in partition['part_b'])

print("=== Final Result ===")
print(f"Final partition: {partition}")
print(f"Final cutsize: {compute_cutsize(nets, partition)}")
print(f"Final areas -> Part A: {final_area_a}, Part B: {final_area_b}")
