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

temp.loop()

# temp.__calculate_best_gain()