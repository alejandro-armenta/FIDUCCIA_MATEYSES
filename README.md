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

