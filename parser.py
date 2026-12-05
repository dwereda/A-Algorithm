#A way to get nodes v
#Then make two sets one OPEN and one CLOSED, where open is a node that we are looking at and closed are the ones that were taken before v
#Start with one node and add it to OPEN v
#Then make f cost g cost and h cost for the maths behind v
#Make a while loop that defines what node is currently OPEN with the lowest f-cost v
#Remove it from OPEN and add it into CLOSED v 
#If current is the target node return this road v
#For every neighbour of the current node v
#If neighbour is not traversable or if its CLOSED v
#Skip to the next neighbour v
#If new path to neighbour is shorter or neighbour is not in OPEN v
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
def h(neighbour):
    dest_lon = G.nodes[dest]['x']
    dest_lat = G.nodes[dest]['y']
    n_lon = G.nodes[neighbour]['x']
    n_lat = G.nodes[neighbour]['y']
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
came_from = {}

OPEN.add(orig)

while OPEN:
    current = min(OPEN, key=lambda node: f_score.get(node, float('inf')))

    OPEN.remove(current)
    CLOSED.add(current)

    if current == dest:
        print("Path found!")
        break

    #Get all neighbours of current
    neighbours = list(G.successors(current))

    #Skip neighbours already CLOSED
    for neighbour in neighbours:
        if neighbour in CLOSED:
            continue

    #Calculate the g-score:
    #g_tenative = g(current) + distance(current,neighbour)

        edge_length = G[current][neighbour][0].get('length', 1)
        tentative_g = g_score[current] + edge_length
    
    #Check whether this is better rout to that neighbour
     #If it is better, update its g-score, f-score, and parent
    if tentative_g < g_score.get(neighbour, float('inf')):
        came_from[neighbour] = current
        g_score[neighbour] = tentative_g
        f_score[neighbour] = tentative_g + h(neighbour)
    
    #Add it to OPEN if it isn't already there
