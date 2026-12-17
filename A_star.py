import math

import osmnx as ox

def astar(start, end):

    G = ox.load_graphml("data/siedlce.graphml")

    OPEN = set()
    CLOSED = set()

    #Distance from end node
    def h(neighbour):
        end_lon = G.nodes[end]['x']
        end_lat = G.nodes[end]['y']
        n_lon = G.nodes[neighbour]['x']
        n_lat = G.nodes[neighbour]['y']
        lat1 = math.radians(n_lat)
        lon1 = math.radians(n_lon)
        lat2 = math.radians(end_lat)
        lon2 = math.radians(end_lon)
        del_lat = lat2 - lat1
        del_lon = lon2 - lon1
        a = math.sin(del_lat/2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(del_lon/2) ** 2
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        distance = 6371000 * c
        return distance

    g_score = {start: 0}
    f_score = {start: g_score[start] + h(start)}
    came_from = {}

    OPEN.add(start)

    while OPEN:
        current = min(OPEN, key=lambda node: f_score.get(node, float('inf')))

        OPEN.remove(current)
        CLOSED.add(current)

        if current == end:
            break

        #Get all neighbours of current
        neighbours = list(G.successors(current))

        #Skip neighbours already CLOSED
        for neighbour in neighbours:
            if neighbour in CLOSED:
                continue

            #Calculate the g-score:
            edge_length = min(attr.get("length", 1) for attr in G[current][neighbour].values())
            tentative_g = g_score[current] + edge_length
        
        #Check whether this is better route to that neighbour
        #If it is better, update its g-score, f-score, and parent
            if tentative_g < g_score.get(neighbour, float('inf')):
                came_from[neighbour] = current
                g_score[neighbour] = tentative_g
                f_score[neighbour] = tentative_g + h(neighbour)

        #Add it to OPEN if it isn't already there
                if neighbour not in OPEN:
                    OPEN.add(neighbour)

    path = []

    if current == end:
        node = end
        while node in came_from:
            path.append(node)
            node = came_from[node]
        path.append(start)
        path.reverse()
    return (path, g_score[end])