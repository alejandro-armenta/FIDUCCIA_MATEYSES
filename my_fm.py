
class fm:

    def __init__(self, nets, areas, initial_partition, ratio_factor):

        area_v = 0.0

        for k, v in areas.items():
            area_v += v

        print(area_v)

    def loop(self, initial_a, initial_b):

        if initial_a == None and initial_b == None:
            # bloque de inicializacion
            self.original_a = set()
            self.original_b = set()

            self.cells
