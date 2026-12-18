import heapq

# uses kahns algorithm


def topological_sort(adj):
    # count incoming arrows in degree
    # print(adj)

    in_degree = {i: 0.0 for i in adj}

    for u in adj:
        for v in adj[u]:
            in_degree[v] += 1

    # print(in_degree)

    # if cell has no prerequisites it can be placed inmediately

    heap = [i for i, j in in_degree.items() if j == 0]

    heapq.heapify(heap)

    # print(heap)

    order = []

    while heap:

        a = heapq.heappop(heap)

        order.append(a)

        for v in adj[a]:

            in_degree[v] -= 1

            if in_degree[v] == 0:
                heapq.heappush(heap, v)

    # print(order)

    return order


def graphs_to_sequence_pair(hcg, vcg):
    # print(hcg)
    # print(vcg)

    blocks = [i for i in hcg if i not in {'s', 't'}]

    # print(blocks)

    graph_plus = {i: set() for i in blocks}
    graph_minus = {i: set() for i in blocks}

    # esta madre no tiene s t ni adelante ni atras

    for u in blocks:
        for v in hcg[u]:
            if v in {'s', 't'}:
                continue
            graph_plus[u].add(v)
            graph_minus[u].add(v)

    for u in blocks:
        for v in vcg[u]:
            if v in {'s', 't'}:
                continue
            graph_plus[v].add(u)
            graph_minus[u].add(v)

    a = topological_sort(graph_plus)

    b = topological_sort(graph_minus)

    # [a,b,c,d,e]

    return a, b
