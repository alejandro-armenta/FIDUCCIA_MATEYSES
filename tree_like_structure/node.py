from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set


@dataclass
class FMStateNode:
    """Represents a single partition state in the FM transition tree."""
    pass_num: int
    step_num: int
    moved_cell: Optional[str]          # None for the root/initial state
    from_part: Optional[int]           # 0 or 1 (None for root)
    to_part: Optional[int]             # 0 or 1 (None for root)
    move_gain: int = 0                 # Instantaneous gain g(c) of this move
    cumulative_gain: int = 0           # Total gain G_k from the start of the pass
    cut_size: int = 0                  # Current cut cost at this state
    partition: Dict[str, int] = field(default_factory=dict)  # {cell: 0 or 1}
    locked_cells: Set[str] = field(default_factory=set)

    # Tree pointers
    parent: Optional["FMStateNode"] = None
    children: List["FMStateNode"] = field(default_factory=list)
    is_pass_best: bool = False         # Marks the rollback state chosen for next pass

    def add_transition(
        self,
        moved_cell: str,
        move_gain: int,
        new_cut_size: int,
    ) -> "FMStateNode":
        """Creates and attaches a child state resulting from moving one cell."""
        old_part = self.partition[moved_cell]
        new_part = 1 - old_part

        # Copy partition and locked set for the new state node
        new_partition = self.partition.copy()
        new_partition[moved_cell] = new_part

        new_locked = self.locked_cells.copy()
        new_locked.add(moved_cell)

        child = FMStateNode(
            pass_num=self.pass_num,
            step_num=self.step_num + 1,
            moved_cell=moved_cell,
            from_part=old_part,
            to_part=new_part,
            move_gain=move_gain,
            cumulative_gain=self.cumulative_gain + move_gain,
            cut_size=new_cut_size,
            partition=new_partition,
            locked_cells=new_locked,
            parent=self,
        )
        self.children.append(child)
        return child

    def start_next_pass(self) -> "FMStateNode":
        """
        Creates a new pass branch from this node (typically the best state of a pass),
        resetting locked cells and cumulative gain for the new pass.
        """
        self.is_pass_best = True
        next_pass_root = FMStateNode(
            pass_num=self.pass_num + 1,
            step_num=0,
            moved_cell=None,
            from_part=None,
            to_part=None,
            move_gain=0,
            cumulative_gain=0,
            cut_size=self.cut_size,
            partition=self.partition.copy(),
            locked_cells=set(),
            parent=self,
        )
        self.children.append(next_pass_root)
        return next_pass_root


class FMTransitionTree:
    def __init__(self, initial_partition: Dict[str, int], initial_cut: int):
        self.root = FMStateNode(
            pass_num=1,
            step_num=0,
            moved_cell=None,
            from_part=None,
            to_part=None,
            cut_size=initial_cut,
            partition=initial_partition.copy(),
        )
        self.current: FMStateNode = self.root
        self.best_overall: FMStateNode = self.root

    def record_move(self, cell: str, gain: int, new_cut: int) -> FMStateNode:
        """Advances the current state by one single-cell move."""
        self.current = self.current.add_transition(cell, gain, new_cut)
        if self.current.cut_size < self.best_overall.cut_size:
            self.best_overall = self.current
        return self.current

    def rollback_to_best_in_pass(self, pass_start: FMStateNode) -> FMStateNode:
        """
        Finds the node with the highest cumulative gain in the current pass
        and branches a new pass from it.
        """
        best_node = pass_start
        curr = pass_start
        while curr.children:
            # Follow the linear chain of tentative moves in this pass
            curr = curr.children[-1]
            if curr.cumulative_gain > best_node.cumulative_gain:
                best_node = curr

        if best_node.cumulative_gain <= 0:
            return best_node  # Termination condition reached

        self.current = best_node.start_next_pass()
        return self.current

    def print_tree(self, node: Optional[FMStateNode] = None, indent: str = "") -> None:
        """Prints an ASCII visualization of all state transitions and rollbacks."""
        if node is None:
            node = self.root

        if node.moved_cell is None:
            label = f"[Pass {node.pass_num} Start] Cut={node.cut_size}"
        else:
            star = " ★ (Rollback Point)" if node.is_pass_best else ""
            label = (
                f"Move {node.moved_cell} ({node.from_part}->{node.to_part}) | "
                f"gain={node.move_gain:+d}, G={node.cumulative_gain:+d}, "
                f"Cut={node.cut_size}{star}"
            )

        print(f"{indent}└── {label}")
        for child in node.children:
            self.print_tree(child, indent + "    ")
