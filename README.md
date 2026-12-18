<b> netlist partitioning: </b>

- pones esos nodos en su lugar y tamano

- porque eso define el tamano

- hasta aqui no a sido puesto

<b> Chip planning: </b>

- floorplanning

    - locations and dimensions of these shapes based on the areas and aspect ratios

    - reduce wire length and improve timing

    - optimize chip size.

- pin assignment

    - is related to floorplanning is the same.

- power planning

    - power planning builds the power supply network

    - power and ground nets, appropiate supply voltage.


<b> Good chip planning enables better placement and routing solutions.</b>


determine the internal characteristics of the blocks 

external charateristics of the blocks.


## floorplanning

si trae placement finding locations

connection routing wirelength estimation

module shape optimization 

the area of each module

le estas injectando mas informacion 

all potential aspect ratios of each module

the netlist of all external connections to the module.


floorplan area minimization


find a floorplan with minimal total area enclosed by its global bounding box.

floorplan design optimizes the locations and the aspect ratios

se optimiza la ubicacion la orientacion la posicion de los pines la posicion del poder

static timing analysis

the floorplan is modified to shorten critical interconnects 

tienes que rehacer el floorplan si no llega la senal a tiempo


objective functions for floorplanning

# global bounding box

circuit performance yield and manufacturing cost

se tiene que encontrar lo de adentro primero para que se cree la organizacion fija de los componentes y sea el mas chiquito area.

y despues se saca el mas grande.

empiezas de abajo hacia arriba.

area minimization

aspect ratio as close as to target value.

a square chip is more desirable aspect ratio 1

# total wirelength

mas largo el cable mas <b> poder </b> necesitas para que pase la corriente por ahi. 

por eso se achica.

power minimization may also seek to shorten all routes.

manufacturing cost makes all wires shorter.

there may not be routing resources to complete all connections.

tienes que minizar el largo de la ruta.

<!-- son arboles -->

connection matrix C

minimum spanning tree

the total 

distance * number of cables = total distance


minimum spanning tree cost of net net 

Lmnst(net)

steiner minimum tress in a weighted graph.

Combination of Area and Total wirelength

wirelength is optimized based on a constraint

un constraint es diferente a una optimizacion

si quieres lograr un chip mas rapido aqui esta el secreto.

static timing analysis to identify interconnects that lie on critical paths.

if timing is violated the floorplan is modified para que no se viole el tiempo.

regla numero 1 de los chips, no se puede violar el tiempo. 

# Terminology

<b> rectangular dissection: </b> nonoverlapping rectangles

<b> slicing floorplan: </b> is a rectangular dissection obtained by repeatedly dividing each rectangle recursively, starting with the entire chip area, into two smaller rectangles using an horizontal or vertical cutline.

<!-- el chip la logica -->

<b> slicing tree: </b> is an ordered binary treewith k leaves and k-1 internal nodes where each leave
represents a block and each internal node represents an horizontal or vertical cutline. 
every slicing flooplan can be represented by a slicing tree. another characteristic is has two children 
whose left right order determines the location of the blocks relative to the cutline.

<!-- se utilizaba un arbol de  rojos y negros  -->
<!-- un arbol de slicing  -->

# non slicing floor plan 

![ale](nonslicing.png)

# slicing floor plan

![ale](tree.png)

# hierarchical floorplan 

can have wheels

![ale](wheel.png)

# order 

number of childs

# constraint graph pair

is a floorplan representation that consists o two directed graphs

- vertical constraint graph 

- horizontal constraint graph

floorplan

son productos del floorplan

- horizontal constraint graph dirigido

- vertical constraint graph 

node weights represent the heights of the corresponding blocks.

es que conexiones hay de forma vertical

es que conexiones hay de forma horizontal

the longest path in vcg is the minimum heihgt 

the longest pathis the minimum width.


# sequence pair 

block permutations.

s+ a b  S_ a b left

S+ a b  S_ b a above



    floor plan   ->   constraint graph pair   ->     sequence pair

                    t

                    ^
                    |
         
         create nodes a b c d e 

                    ^
                    |

                    s    



        s   ->  create nodes a b c d e    ->  t 


add a directed edge if mi is below mj

si importan las posiciones

# floorplan to sequence pair

te esta diciendo posiciones de los bloques relativos a otros bloques 

solo se generan dos listas s+ y s_

by reading the relative spatial constraints from vcg and hcg


# sequence pair to floorplan

the origin denotes the starting location at which the first block should be placed.

packing direction is left and down.

finding the x coordinates of each block = lcs(S+ , S_)
finding the y coordinates of each block = lcs(S+R, S_)









