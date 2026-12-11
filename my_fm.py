
class fm:

    def __init__(self, nets):

        self.nets = {k: 0 for k, v in nets.items()}

        all_cells = set()

        for net_id, cells in self.nets.items():
            pass

        self.cells = list(all_cells)

    def loop(self, initial_a, initial_b):

        if initial_a == None and initial_b == None:
            # bloque de inicializacion
            self.original_a = set()
            self.original_b = set()

            self.cells
