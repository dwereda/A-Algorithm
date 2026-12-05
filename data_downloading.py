import osmnx as ox

G = ox.graph_from_point((52.16404099886361, 22.283833302780724), dist=500, network_type='drive')

ox.io.save_graphml(G, filepath="siedlce_test.graphml")