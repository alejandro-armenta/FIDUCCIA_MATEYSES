from functions_kl import *

sample_graph = {
    "a": {"b": 1, "e": 1, "f": 1},
    "b": {"a": 1, "e": 1, "f": 1},
    "c": {"d": 1, "g": 1, "h": 1, "f": 1},
    "d": {"c": 1, "g": 1, "h": 1},
    "e": {"a": 1, "b": 1, "f": 1},
    "f": {"a": 1, "b": 1, "e": 1, "c": 1},
    "g": {"c": 1, "d": 1, "h": 1},
    "h": {"c": 1, "d": 1, "g": 1}
}

# aqui esta harcodeado la parte b

part_a = {"a", "b", "c", "d"}
part_b = {"e", "f", "g", "h"}


temp = kl(sample_graph, part_a, part_b)

a = temp.calculate_cut_cost()

print(a)

d_values = temp.compute_d()

print(d_values)

best_gain, best_pair = temp.calculate_best_gain(d_values)

print(best_gain, best_pair)

a_max, b_max = best_pair

# temp.swap_nodes(unswapped_a, a_max, unswapped_b, b_max)

# d_values = compute_d(sample_graph, unswapped_a, unswapped_b)

# best_gain, best_pair = calculate_best_gain(
#     sample_graph, d_values, unswapped_a, unswapped_b)


# print(best_gain, best_pair)

# a_max, b_max = best_pair

# swap_nodes(unswapped_a, a_max, unswapped_b, b_max)

# remove_nodes(unswapped_a,)

# print(unswapped_a, unswapped_b)

# d_values = compute_d(sample_graph, unswapped_a, unswapped_b)

# print(d_values)

# # solo lo tienes que quitar de aqui

# best_gain, best_pair = calculate_best_gain(
#     sample_graph, d_values, unswapped_a, unswapped_b)

# print(best_gain, best_pair)

# a_max, b_max = best_pair

# swap_nodes(unswapped_a, a_max, unswapped_b, b_max)
