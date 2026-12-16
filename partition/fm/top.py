import copy

from ratio_factor import compute_ratio_factor, compute_optimal_area_a
from partition.fm.calculate_gains import compute_initial_gains, update_gains_after_move


def compute_cutsize(nets, partition):
    return sum(
        1 for cells in nets.values()
        if (cells & partition['part_a']) and (cells & partition['part_b'])
    )


# Real gate-level netlist derived from ISCAS'89 s27
# Nodes include Primary Inputs (G0-G3), D Flip-Flops (DFF_0-DFF_2), and Logic Gates (G8-G17)
nets = {
    'n_G0':   {'G0', 'G14'},
    'n_G1':   {'G1', 'G8', 'G17'},
    'n_G2':   {'G2', 'G16'},
    'n_G3':   {'G3', 'G15'},
    'n_G5':   {'DFF_0', 'G12', 'G17'},
    'n_G6':   {'DFF_1', 'G15'},
    'n_G7':   {'DFF_2', 'G13'},
    'n_G8':   {'G8', 'G11', 'G14'},
    'n_G9':   {'G9', 'G11'},
    'n_G10':  {'G10', 'DFF_0'},
    'n_G11':  {'G11', 'DFF_1', 'G10'},
    'n_G12':  {'G12', 'G9', 'G16'},
    'n_G13':  {'G13', 'DFF_2', 'G9'},
    'n_G14':  {'G14', 'G10'},
    'n_G15':  {'G15', 'G12'},
    'n_G16':  {'G16', 'G13'},
    'n_G17':  {'G17', 'G8'}
}

# Realistic standard-cell areas (DFFs are larger than simple inverters/2-input gates)
areas = {
    'G0': 1, 'G1': 1, 'G2': 1, 'G3': 1,
    'DFF_0': 6, 'DFF_1': 6, 'DFF_2': 6,
    'G8': 2, 'G9': 2, 'G10': 2, 'G11': 2,
    'G12': 2, 'G13': 2, 'G14': 1, 'G15': 2,
    'G16': 2, 'G17': 2
}

# Initial balanced partition (Total Area = 42; Area A = 21, Area B = 21)
partition = {
    'part_a': {'G0', 'G1', 'DFF_0', 'G8', 'G9', 'G10', 'G11', 'G14', 'G15', 'G16'},
    'part_b': {'G2', 'G3', 'DFF_1', 'DFF_2', 'G12', 'G13', 'G17'}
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

            cell, gain = item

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

        # esta va cambiando en cada step y best area diff se queda fijo

        current_area_diff = abs(current_area_a - optimal_area_a)

        # en dado caso que sean iguales hay un diferenciador de differencia de areas
        if cumulative_gain > max_cumulative_gain or (cumulative_gain == max_cumulative_gain and max_cumulative_gain > 0.0 and current_area_diff < best_area_diff):

            print("max cumulative gain achieved")

            max_cumulative_gain = cumulative_gain

            best_area_diff = current_area_diff

            best_partition = copy.deepcopy(partition)

    partition = copy.deepcopy(best_partition)

    print("Max cumulative gain:", max_cumulative_gain)
    print("Partition:", partition)
    print("Cut Size:", compute_cutsize(nets, partition))

    if max_cumulative_gain <= 0.0:
        break
