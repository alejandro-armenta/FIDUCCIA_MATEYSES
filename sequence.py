def graphs_to_sequence_pair(hcg, vcg):
    # print(hcg)
    # print(vcg)

    blocks = [i for i in hcg if i not in {'s', 't'}]

    print(blocks)

    a = {i: set() for i in blocks}
    b = {i: set() for i in blocks}

    print(a)
    print(b)
