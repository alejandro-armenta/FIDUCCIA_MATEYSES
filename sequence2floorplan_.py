def compute_lcs_positions(s1, s2, weights):
    pass


def pack_sequence_pairs(s_plus, s_minus, dimensions):
    """

    converts sequences (S+, S-) and dimensions {block: (width, height)}

    into packed bounding boxes {block: (x1,y1,x2,y2)} and total W H.

    """

    packed_blocks = []
    width = 0.0
    height = 0.0

    # se rompe en dos en widths y en heights

    # aqui esta ese bloque que rompe la estructura

    widths = {b: w for b, (w, h) in dimensions.items()}

    heights = {b: h for b, (w, h) in dimensions.items()}

    x_pos, total_w = compute_lcs_positions(s_plus, s_minus, widths)

    y_pos, total_h = compute_lcs_positions(list(reversed(s_plus)), s_minus, heights)

    return packed_blocks, width, height
