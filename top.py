total_area = sum(areas.values())
max_cell_area = max(areas.values())

# Define valid area bounds for part_a
min_area_a = (ratio_factor * total_area) - max_cell_area
max_area_a = (ratio_factor * total_area) + max_cell_area

# Filter unlocked cells and sort them by gain (highest to lowest)
unlocked_gains = {cell: g for cell, g in gains.items() if cell not in locked}
sorted_candidates = sorted(unlocked_gains.items(), key=lambda item: item[1], reverse=True)

selected_cell = None
selected_gain = None

for cell, gain in sorted_candidates:
    # Calculate hypothetical new area of part_a
    if cell in partition['part_a']:
        new_area_a = area_a - areas[cell]
    else:
        new_area_a = area_a + areas[cell]

    # Check if the move satisfies the balance criterion
    if min_area_a <= new_area_a <= max_area_a:
        selected_cell = cell
        selected_gain = gain
        area_a = new_area_a
        break

if selected_cell is not None:
    # 1. Perform the move
    if selected_cell in partition['part_a']:
        partition['part_a'].remove(selected_cell)
        partition['part_b'].add(selected_cell)
    else:
        partition['part_b'].remove(selected_cell)
        partition['part_a'].add(selected_cell)

    # 2. Lock the moved cell
    locked.add(selected_cell)

    # 3. Update gains incrementally for the remaining unlocked cells
    # (Adjust arguments below if your update_gains_after_move signature differs)
    gains = update_gains_after_move(
        nets=nets,
        partition=partition,
        gains=gains,
        moved_cell=selected_cell,
        locked=locked
    )

    print(f"Moved cell: '{selected_cell}' (Gain: {selected_gain})")
    print(f"New partition: {partition}")
    print(f"New area_a: {area_a} (Bounds: [{min_area_a:.2f}, {max_area_a:.2f}])")
    print(f"Updated gains: {gains}")
else:
    print("No valid move satisfies the balance criterion.")
