from collections import defaultdict
import numpy as np


class fm:
    def __init__(self, nets, cell_weights=None, balance_ratio=0.5, tolerance=0.1):
        """
        nets: dict mapping net_id -> iterable of cell_ids, or list of iterables.
              Example: {'n1': ['a', 'b', 'c'], 'n2': ['b', 'd']}
        cell_weights: dict mapping cell_id -> float/int area (defaults to 1.0 per cell).
        balance_ratio: target area fraction for partition A (default 0.5).
        tolerance: allowed deviation from balance_ratio (e.g., 0.1 allows 40% to 60%).
        """
        if isinstance(nets, dict):
            self.nets = {k: list(set(v)) for k, v in nets.items() if len(set(v)) > 1}
        else:
            self.nets = {i: list(set(v)) for i, v in enumerate(nets) if len(set(v)) > 1}

        # Build cell-to-nets adjacency map
        self.cell_nets = defaultdict(list)
        all_cells = set()
        for net_id, cells in self.nets.items():
            for c in cells:
                self.cell_nets[c].append(net_id)
                all_cells.add(c)

        if cell_weights:
            all_cells.update(cell_weights.keys())
            self.cell_weights = {c: float(cell_weights.get(c, 1.0)) for c in all_cells}
        else:
            self.cell_weights = {c: 1.0 for c in all_cells}

        self.cells = list(all_cells)
        self.total_area = sum(self.cell_weights.values())
        self.max_cell_area = max(self.cell_weights.values()) if self.cells else 0.0

        # Area bounds for Partition A: [min_area_a, max_area_a]
        min_bound = (balance_ratio - tolerance) * self.total_area
        max_bound = (balance_ratio + tolerance) * self.total_area
        # Ensure bounds are at least wide enough to allow moving the largest cell
        if max_bound - min_bound < self.max_cell_area:
            mid_area = balance_ratio * self.total_area
            min_bound = mid_area - (self.max_cell_area / 2.0)
            max_bound = mid_area + (self.max_cell_area / 2.0)

        self.min_area_a = max(0.0, min_bound)
        self.max_area_a = min(self.total_area, max_bound)

        self.p_max = max((len(n) for n in self.cell_nets.values()), default=0)

    def __calculate_cut_cost(self, part_a, part_b):
        """Counts how many hyperedges (nets) have at least one cell in both partitions."""
        cut_cost = 0
        for cells in self.nets.values():
            in_a = any(c in part_a for c in cells)
            in_b = any(c in part_b for c in cells)
            if in_a and in_b:
                cut_cost += 1
        return cut_cost

    def __is_balance_valid(self, new_area_a):
        return self.min_area_a - 1e-9 <= new_area_a <= self.max_area_a + 1e-9

    def __initialize_pass(self, part_a, part_b):
        self.a_d = set(part_a)
        self.b_d = set(part_b)
        self.area_a = sum(self.cell_weights[c] for c in self.a_d)

        self.locked = set()
        self.gains = {}
        self.buckets = {g: set() for g in range(-self.p_max, self.p_max + 1)}

        # Track pin distribution per net: [count_in_A, count_in_B]
        self.net_dist = {}
        for net_id, cells in self.nets.items():
            count_a = sum(1 for c in cells if c in self.a_d)
            count_b = len(cells) - count_a
            self.net_dist[net_id] = [count_a, count_b]

        # Compute initial gains for all free cells
        for c in self.cells:
            g = self.__compute_cell_gain(c)
            self.gains[c] = g
            self.buckets[g].add(c)

        self.all_gains = []
        self.all_moves = []

    def __compute_cell_gain(self, cell):
        """
        Gain of moving 'cell' from its From-partition (F) to To-partition (T):
        +1 for every incident net where F(n) == 1 (moving cell removes net from cut)
        -1 for every incident net where T(n) == 0 (moving cell adds net to cut)
        """
        in_a = cell in self.a_d
        gain = 0
        for net_id in self.cell_nets[cell]:
            count_a, count_b = self.net_dist[net_id]
            f_count = count_a if in_a else count_b
            t_count = count_b if in_a else count_a

            if f_count == 1:
                gain += 1
            if t_count == 0:
                gain -= 1
        return gain

    def __select_best_cell(self):
        """Scans gain buckets from +P_max down to -P_max for the highest-gain legal move."""
        for g in range(self.p_max, -self.p_max - 1, -1):
            if not self.buckets[g]:
                continue
            for cell in self.buckets[g]:
                w = self.cell_weights[cell]
                if cell in self.a_d:
                    new_area_a = self.area_a - w
                else:
                    new_area_a = self.area_a + w

                if self.__is_balance_valid(new_area_a):
                    return cell, g
        return None, None

    def __update_gain(self, cell, delta):
        if cell in self.locked or delta == 0:
            return
        old_g = self.gains[cell]
        new_g = old_g + delta
        self.buckets[old_g].remove(cell)
        self.gains[cell] = new_g
        self.buckets[new_g].add(cell)

    def __move_and_update_neighbors(self, base_cell, gain):
        """Moves base_cell across the cut, locks it, and incrementally updates neighbor gains."""
        from_a = base_cell in self.a_d
        w = self.cell_weights[base_cell]

        # 1. Remove base_cell from its bucket and lock it
        self.buckets[gain].remove(base_cell)
        self.locked.add(base_cell)

        # 2. Update partitions and area
        if from_a:
            self.a_d.remove(base_cell)
            self.b_d.add(base_cell)
            self.area_a -= w
        else:
            self.b_d.remove(base_cell)
            self.a_d.add(base_cell)
            self.area_a += w

        self.all_gains.append(gain)
        self.all_moves.append(base_cell)

        # 3. Incremental gain update on all nets incident to base_cell (Fiduccia-Mattheyses rules)
        for net_id in self.cell_nets[base_cell]:
            count_a, count_b = self.net_dist[net_id]
            # Counts BEFORE the move
            f_before = count_a if from_a else count_b
            t_before = count_b if from_a else count_a

            # Critical net checks before updating net distribution
            if t_before == 0:
                for neighbor in self.nets[net_id]:
                    self.__update_gain(neighbor, +1)
            elif t_before == 1:
                for neighbor in self.nets[net_id]:
                    # Find the single cell that was in T
                    if (from_a and neighbor in self.b_d) or (not from_a and neighbor in self.a_d):
                        self.__update_gain(neighbor, -1)

            # Update net distribution to reflect base_cell's move
            if from_a:
                self.net_dist[net_id] = [count_a - 1, count_b + 1]
            else:
                self.net_dist[net_id] = [count_a + 1, count_b - 1]

            f_after = f_before - 1
            t_after = t_before + 1

            # Critical net checks after updating net distribution
            if f_after == 0:
                for neighbor in self.nets[net_id]:
                    self.__update_gain(neighbor, -1)
            elif f_after == 1:
                for neighbor in self.nets[net_id]:
                    # Find the single cell remaining in F
                    if (from_a and neighbor in self.a_d) or (not from_a and neighbor in self.b_d):
                        self.__update_gain(neighbor, +1)

    def move_cell(self, set_a, set_b, cell):
        if cell in set_a:
            set_a.remove(cell)
            set_b.add(cell)
        else:
            set_b.remove(cell)
            set_a.add(cell)

    def loop(self, initial_a=None, initial_b=None):
        if not self.cells:
            return 0, set(), set()

        # Build an initial area-balanced partition if none is provided
        if initial_a is not None and initial_b is not None:
            self.a_original = set(initial_a)
            self.b_original = set(initial_b)
        else:
            self.a_original = set()
            self.b_original = set()
            running_area_a = 0.0
            target_area = (self.min_area_a + self.max_area_a) / 2.0
            for c in self.cells:
                if running_area_a + self.cell_weights[c] <= target_area + 1e-9:
                    self.a_original.add(c)
                    running_area_a += self.cell_weights[c]
                else:
                    self.b_original.add(c)

        while True:
            # utiliza las mismas variables que yo jeje

            self.__initialize_pass(self.a_original, self.b_original)

            while len(self.locked) < len(self.cells):
                best_cell, best_gain = self.__select_best_cell()
                if best_cell is None:
                    break  # No remaining unlocked cell can move without violating area balance
                self.__move_and_update_neighbors(best_cell, best_gain)

            if not self.all_gains:
                break

            cumulative_gain = 0
            cumulative_gain_list = []
            for g in self.all_gains:
                cumulative_gain += g
                cumulative_gain_list.append(cumulative_gain)

            max_index = int(np.argmax(cumulative_gain_list))

            if cumulative_gain_list[max_index] > 0:
                for j in range(max_index + 1):
                    self.move_cell(self.a_original, self.b_original, self.all_moves[j])
            else:
                break

        final_cut = self.__calculate_cut_cost(self.a_original, self.b_original)
        return final_cut, self.a_original, self.b_original
