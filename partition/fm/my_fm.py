
import numpy as np


class fm:

    def __init__(self, nets, areas, initial_partition, ratio_factor):

        area_v = 0.0

        area_max_v = 0.0

        values = list(areas.values())

        area_v = sum(values)

        area_max_v = max(values)

        min_area = ratio_factor * area_v - area_max_v

        max_area = ratio_factor * area_v + area_max_v

        FS

        print(min_area, max_area)

    def loop(self, initial_a, initial_b):

        if initial_a == None and initial_b == None:
            # bloque de inicializacion
            self.original_a = set()
            self.original_b = set()

            self.cells
