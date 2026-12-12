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

by minimizing the number of wires crossing between them.

# FSA = 0.0


# estas limitando el area de a entre 1 y 11
# si tu le quitas area a a va a estar bien mientras este mayor a 1
# no le pudes quitar mucha area ni tampoco poner mucha area
# por ende controlas a b porque depende de a


# n3 and n4 only have a in A

# number of nets connected to the cell a n3 where a is the only cell moving a removes this netes from the cut

# si mueves a para aya n2 sige en A tambien n1


# n3 y n4


# si mueves b no ganas nada porque sus nets estarian cortadas

# from side de cada celula
# esto tiene que ver con ahorita

# estas son positivas

# To empty de cada celula

# uncut nets connected to a

# moving a adds this nets to the cut
# estas son inserciones al cut

# estas son negativas

# si es zero significa que no ganas nada porque ganaste lo mismas liberaciones que cortes

# si es positivo ganaste mas liberaciones

# si es negativo ganaste mas cortes

# esto es para calcular el gain

