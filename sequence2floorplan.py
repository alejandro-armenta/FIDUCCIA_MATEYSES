import matplotlib.pyplot as plt
import matplotlib.patches as patches
import os
os.environ["QT_QPA_PLATFORM"] = "xcb"


def compute_lcs_positions(s1, s2, weights):
    """
    Runs one 1D LCS packing pass over sequences s1 and s2.
    Returns (positions_dict, total_span).
    """
    n = len(s2)
    # Map each block to its 0-based index in s2
    block_order = {block: idx for idx, block in enumerate(s2)}
    lengths = [0] * n
    positions = {}

    for block in s1:
        idx = block_order[block]
        pos = lengths[idx]
        positions[block] = pos
        t_span = pos + weights[block]

        # Update lengths from idx to n - 1 with the new maximum reach
        for j in range(idx, n):
            if t_span > lengths[j]:
                lengths[j] = t_span

    total_span = lengths[-1] if n > 0 else 0
    return positions, total_span


def pack_sequence_pair(s_plus, s_minus, dimensions):
    """
    Converts (S+, S-) and dimensions {block: (width, height)} into
    packed bounding boxes {block: (x1, y1, x2, y2)} and total (W, H).
    """
    widths = {b: w for b, (w, h) in dimensions.items()}
    heights = {b: h for b, (w, h) in dimensions.items()}

    # 1. Find x-coordinates using S+ and widths
    x_pos, total_w = compute_lcs_positions(s_plus, s_minus, widths)

    # 2. Find y-coordinates using reversed S+ and heights
    y_pos, total_h = compute_lcs_positions(list(reversed(s_plus)), s_minus, heights)

    # Combine into (x1, y1, x2, y2) bounding boxes
    packed_blocks = {}
    for b in s_plus:
        w, h = dimensions[b]
        x1, y1 = x_pos[b], y_pos[b]
        packed_blocks[b] = (x1, y1, x1 + w, y1 + h)

    return packed_blocks, total_w, total_h


def plot_packed_floorplan(packed_blocks, total_w, total_h):
    fig, ax = plt.subplots(figsize=(6, 4.5))
    colors = ["#B3CDE3", "#CCEBC5", "#FBB4AE", "#DECBE4", "#FED9A6", "#FFFFCC"]

    for idx, (name, (x1, y1, x2, y2)) in enumerate(packed_blocks.items()):
        w, h = x2 - x1, y2 - y1
        rect = patches.Rectangle(
            (x1, y1),
            w,
            h,
            linewidth=2,
            edgecolor="#111111",
            facecolor=colors[idx % len(colors)],
        )
        ax.add_patch(rect)
        ax.text(
            x1 + w / 2,
            y1 + h / 2,
            f"{name}\n({x1},{y1})",
            ha="center",
            va="center",
            fontsize=11,
            fontweight="bold",
        )

    ax.set_xlim(0, total_w)
    ax.set_ylim(0, total_h)
    ax.set_xticks(range(0, total_w + 1, 2))
    ax.set_yticks(range(0, total_h + 1, 1))
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.set_aspect("equal")
    ax.set_title(
        f"Packed Floorplan (W = {total_w}, H = {total_h}, Area = {total_w * total_h})",
        fontsize=12,
        fontweight="bold",
        pad=10,
    )

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    # Example from the textbook
    s_plus = ["a", "c", "d", "b", "e"]
    s_minus = ["c", "d", "a", "e", "b"]

    dimensions = {
        "a": (8, 4),
        "b": (4, 3),
        "c": (4, 5),
        "d": (4, 5),
        "e": (4, 6),
    }

    packed_blocks, width, height = pack_sequence_pair(s_plus, s_minus, dimensions)

    print(f"Floorplan Size: W = {width}, H = {height}, Area = {width * height}")
    for name in sorted(packed_blocks):
        x1, y1, x2, y2 = packed_blocks[name]
        print(f"Block {name}: bottom-left=({x1}, {y1}), top-right=({x2}, {y2})")

    plot_packed_floorplan(packed_blocks, width, height)
