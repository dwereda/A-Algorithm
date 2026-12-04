#A way to get nodes v
#Then make two sets one OPEN and one CLOSED, where open is a node that we are looking at and closed are the ones that were taken before v
#Start with one node and add it to OPEN v
#Then make f cost g cost and h cost for the maths behind v
#Make a while loop that defines what node is currently OPEN with the lowest f-cost v
#Remove it from OPEN and add it into CLOSED v 
#If current is the target node return this road v
#For every neighbour of the current node
#If neighbour is not traversable or if its CLOSED
#Skip to the next neighbour
#If new path to neighbour is shorter or neighbour is not in OPEN
#set f-cost of neighbour
#set parent of neighbour to current
#if neighbour is not in OPEN
#add neighbour to OPEN

import osmnx as ox
import math

G = ox.load_graphml("siedlce_test.graphml")
nodes, edges = ox.convert.graph_to_gdfs(G)

OPEN = set()
CLOSED = set()

orig = ox.distance.nearest_nodes(G, Y=52.1650349, X=22.2829979)
dest = ox.distance.nearest_nodes(G, Y=52.1635219, X=22.2850244)

#Distance from end node
def h(n):
    dest_lon = G.nodes[dest]['x']
    dest_lat = G.nodes[dest]['y']
    n_lon = G.nodes[n]['x']
    n_lat = G.nodes[n]['y']
    lat1 = math.radians(n_lat)
    lon1 = math.radians(n_lon)
    lat2 = math.radians(dest_lat)
    lon2 = math.radians(dest_lon)
    del_lat = lat2 - lat1
    del_lon = lon2 - lon1
    a = math.sin(del_lat/2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(del_lon/2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    distance = 6371000 * c
    return distance

g_score = {orig: 0}
f_score = {orig: g_score[orig] + h(orig)}

OPEN.add(orig)

while OPEN:
    current = min(OPEN, key=lambda node: f_score.get(node, float('inf')))

    OPEN.remove(current)
    CLOSED.add(current)

    if current == dest:
        print("Path found!")
        break

    #Get all neighbours of current
    #Check whether each neighbour is traversable
    #Skip neighbours already CLOSED 
    #Calculate the g-score:
    #g_tenative = g(current) + distance(current,neighbour)
    #Check whether this is better rout to that neighbour
    #If it is better, update its g-score, f-score, and parent
    #Add it to OPEN if it isn't already there
