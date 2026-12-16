def compute_ratio_factor(partition, areas):

    area_a = 0.0
    for c in partition['part_a']:
        area_a += areas[c]

    area_b = 0.0
    for c in partition['part_b']:
        area_b += areas[c]

    ratio_factor = area_a / (area_a + area_b)

    return ratio_factor, area_a, area_b


def compute_optimal_area_a(areas, ratio_factor):

    values = list(areas.values())

    area_v = sum(values)

    optimal_area_a = ratio_factor * area_v

    return optimal_area_a
