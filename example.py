from tree_like_structure.node import FMTransitionTree

# Initial partition: {c1: 0, c2: 0, c3: 1, c4: 1}, initial cut = 4
tree = FMTransitionTree({"c1": 0, "c2": 0, "c3": 1, "c4": 1}, initial_cut=4)
pass1_start = tree.current

# Pass 1 tentative moves (even negative-gain moves are explored until all cells lock)
tree.record_move("c1", gain=+1, new_cut=3)
tree.record_move("c2", gain=+2, new_cut=1)  # Peak cumulative gain G = +3
tree.record_move("c3", gain=-2, new_cut=3)  # G drops to +1
tree.record_move("c4", gain=-1, new_cut=4)  # G drops to 0

# Rollback to peak node (c2) and start Pass 2
pass2_start = tree.rollback_to_best_in_pass(pass1_start)
tree.record_move("c3", gain=-1, new_cut=2)

tree.print_tree()
