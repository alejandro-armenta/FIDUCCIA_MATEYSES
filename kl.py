
def calculate_cut_cost(graph, part_a, part_b) -> float:
    
    cut_weight = 0.0

    for u in part_a:
        print("U:",u)
        for v, weight in graph.get(u,{}).items():
            print("\t", v, weight)

            if v in part_b:
                # print("added")
                cut_weight += weight

    return cut_weight

# esto es un dictionario de dictionarios 
sample_graph = {
    "a":{"b":1,"e":1,"f":1},
    "b":{"a":1,"e":1,"f":1},
    "c":{"d":1,"g":1,"h":1,"f":1},
    "d":{"c":1,"g":1,"h":1},
    "e":{"a":1,"b":1,"f":1},
    "f":{"a":1,"b":1,"e":1,"c":1},
    "g":{"c":1,"d":1,"h":1},
    "h":{"c":1,"d":1,"g":1}
    }

for k,v in sample_graph.items():
    print(k,v)

# estos son sets
part_a = {"a","b","c","d"}
part_b = {"e","f","g","h"}

print(part_a)
print(part_b)

a = calculate_cut_cost(sample_graph, part_a = part_a, part_b = part_b)

print(a)



