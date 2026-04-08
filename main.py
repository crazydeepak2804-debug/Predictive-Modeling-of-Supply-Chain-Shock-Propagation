import networkx as nx

G = nx.DiGraph()

G.add_edge("Steel Supplier", "Auto Factory")
G.add_edge("Auto Factory", "Chennai Port")
G.add_edge("Transport Hub", "Auto Factory")

def simulate_shock(node):
    affected = set()
    stack = [node]

    while stack:
        current = stack.pop()
        for neighbor in G.predecessors(current):
            if neighbor not in affected:
                affected.add(neighbor)
                stack.append(neighbor)

    return affected

# GDP values
gdp_values = {
    "Steel Supplier": 50,
    "Auto Factory": 100,
    "Chennai Port": 200,
    "Transport Hub": 70
}

affected_nodes = simulate_shock("Chennai Port")
print("Affected Nodes:", affected_nodes)

# GDP impact
impact = 0
for node in affected_nodes:
    impact += gdp_values.get(node, 0)

print("GDP Impact:", impact)

centrality = nx.degree_centrality(G)

print("\nCritical Nodes (Chokepoints):")

for node, score in centrality.items():
    print(node, ":", round(score, 2))