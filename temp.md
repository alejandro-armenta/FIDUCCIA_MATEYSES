minimizes cut costs based on nets 

the area of each individual cell is taken into account.

o pins per pass 

the sum of all edge degrees over all edges.

todos los pins

minimize cut cost.

the gain of each individual cell move.

the best prefix moves from within a pass.

during an fm pass, once a cell is moved, it becomes fixed and cannot be moved for the remainder of the pass.

cell1, cell2, cell3, cell4, cell5.

A net is cut if its cells ocupy more than one partition.

otherwise the net is uncut.

the cut set of a partition A 

is the 

    set of all nets that are marked as cut within A.

    partes las nets.


gain

connecciones internas de c:

    FS(c) number of nets connected to c but not connected to any other cells within c partition.


TE(c):

    connected to c 


the maximum positive gain.


the move sequence c1 c2 c3 cm

the ratio factor is the balance of the two partitions.

solo lo partes en dos.

porcentaje de area A y el otro es area b

    ratio_factor = area(A) / (area(A) + area(B))
    
    area(v) = area(a) + area(b)

    area(v) = sumatoria(area (c)) 


the balance criterion enforces the desired ratio factor.


r.area(v) - area max (v) < area(a) < r.area(v) + area max (v)

tienes que mover la base cell across the cut y la lockeas  

max cell gain and whose move does not violate the balance criterion.

cases when a net is critical 

    A(net) = 0 

    A(net) = 1

    B(net) = 0

    B(net) = 1

![temp](critical.png)

tambien tiene la lista de gains pero esta lista puede estar vacia y termina el pase

de ahi para aya es lo mismo pero de ahi para arriba es diferente 

se selecciona la mejor celula y se mueve la celula hacia el otro lado

si no hay celula se termina el ciclo.

se hace una particion inicial 
