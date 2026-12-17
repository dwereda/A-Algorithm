import osmnx as ox

G = ox.graph_from_place("Siedlce, Poland", network_type='drive')

ox.io.save_graphml(G, filepath="data/siedlce.graphml")

nodes, edges = ox.convert.graph_to_gdfs(G)

nodes.to_file('data/siedlce.gpkg', layer='nodes', driver='GPKG')
edges.to_file('data/siedlce.gpkg', layer='edges', driver='GPKG')

print("Downloaded!")