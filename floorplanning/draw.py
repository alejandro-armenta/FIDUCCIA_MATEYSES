from collections import deque
import matplotlib.patches as patches
import matplotlib.pyplot as plt


def compute_dag_layout(adj, horizontal=True):
    """
      Assigns (x, y) coordinates to each node in a DAG using longest-path layering
      from source 's', without requiring external graph libraries.
      """
    # 1. Calculate in-degrees for topological traversal
    in_degree = {u: 0 for u in adj}
    for u in adj:
        for v in adj[u]:
            in_degree[v] += 1

    # 2. Longest path from 's' determines the layer (rank) of each node
    rank = {u: 0 for u in adj}
    queue = deque([u for u, d in in_degree.items() if d == 0])

    while queue:
        u = queue.popleft()
        for v in adj[u]:
            rank[v] = max(rank[v], rank[u] + 1)
            in_degree[v] -= 1
            if in_degree[v] == 0:
                queue.append(v)

    # 3. Group nodes by rank and spread them evenly along the perpendicular axis
    layers = {}
    for node, r in rank.items():
        layers.setdefault(r, []).append(node)

    pos = {}
    for r, nodes_in_layer in layers.items():
        nodes_in_layer.sort()
        count = len(nodes_in_layer)
        for idx, node in enumerate(nodes_in_layer):
            # Center nodes around 0
            offset = idx - (count - 1) / 2.0
            if horizontal:
                # Left-to-right flow for HCG
                pos[node] = (r, -offset)
            else:
                # Bottom-to-top flow for VCG
                pos[node] = (offset, r)

    return pos


def draw_dag(ax, adj, title, horizontal=True):
    pos = compute_dag_layout(adj, horizontal=horizontal)
    node_radius = 0.22

    # Draw directed edges with arrows shortened to stop at node borders
    for u in adj:
        x1, y1 = pos[u]
        for v in adj[u]:
            x2, y2 = pos[v]
            ax.annotate(
                "",
                xy=(x2, y2),
                xytext=(x1, y1),
                arrowprops=dict(
                    arrowstyle="-|>",
                    color="#333333",
                    lw=1.5,
                    shrinkA=18,
                    shrinkB=18,
                    mutation_scale=14,
                ),
                zorder=1,
            )

    # Draw nodes
    for node, (x, y) in pos.items():
        color = "#FFE082" if node in ("s", "t") else "#90CAF9"
        circle = plt.Circle(
            (x, y),
            node_radius,
            facecolor=color,
            edgecolor="#1E3A5F",
            lw=1.5,
            zorder=2,
        )
        ax.add_patch(circle)
        ax.text(
            x,
            y,
            node,
            ha="center",
            va="center",
            fontsize=11,
            fontweight="bold",
            zorder=3,
        )

    # Adjust view limits with padding
    xs = [p[0] for p in pos.values()]
    ys = [p[1] for p in pos.values()]
    ax.set_xlim(min(xs) - 0.6, max(xs) + 0.6)
    ax.set_ylim(min(ys) - 0.6, max(ys) + 0.6)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title, fontsize=12, fontweight="bold", pad=10)


def plot_floorplan_and_graphs(blocks, hcg, vcg):
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.5))

    # --- Panel 1: Floorplan ---
    ax_fp = axes[0]
    colors = ["#A5D6A7", "#90CAF9", "#FFCC80", "#CE93D8", "#80DEEA", "#EF9A9A"]
    max_x, max_y = 0, 0

    for idx, (name, (x1, y1, x2, y2)) in enumerate(blocks.items()):
        w, h = x2 - x1, y2 - y1
        max_x = max(max_x, x2)
        max_y = max(max_y, y2)

        rect = patches.Rectangle(
            (x1, y1),
            w,
            h,
            linewidth=2,
            edgecolor="#222222",
            facecolor=colors[idx % len(colors)],
        )
        ax_fp.add_patch(rect)
        ax_fp.text(
            x1 + w / 2,
            y1 + h / 2,
            name,
            ha="center",
            va="center",
            fontsize=12,
            fontweight="bold",
        )

    ax_fp.set_xlim(0, max_x)
    ax_fp.set_ylim(0, max_y)
    ax_fp.set_xticks(range(max_x + 1))
    ax_fp.set_yticks(range(max_y + 1))
    ax_fp.grid(True, linestyle="--", alpha=0.4)
    ax_fp.set_aspect("equal")
    ax_fp.set_title("Floorplan", fontsize=12, fontweight="bold", pad=10)

    # --- Panel 2: HCG (Left-to-Right) ---
    draw_dag(axes[1], hcg, "Horizontal Constraint Graph (HCG)", horizontal=True)

    # --- Panel 3: VCG (Bottom-to-Top) ---
    draw_dag(axes[2], vcg, "Vertical Constraint Graph (VCG)", horizontal=False)

    plt.tight_layout()
    plt.savefig('image.png')
