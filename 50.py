def has_cycle_util(graph, v, visited, parent):
    visited[v] = True
    for neighbor in graph[v]:
        if not visited[neighbor]:
            if has_cycle_util(graph, neighbor, visited, v):
                return True
        elif neighbor != parent:
            return True
    return False

def has_cycle(graph):
    visited = [False] * len(graph)
    for v in range(len(graph)):
        if not visited[v]:
            if has_cycle_util(graph, v, visited, -1):
                return True
    return False

# ---- Input ----
n = int(input("Enter number of vertices: "))
graph = [[] for _ in range(n)]

e = int(input("Enter number of edges: "))
print("Enter edges (u v):")
for _ in range(e):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)  # undirected

print("Graph contains cycle:", has_cycle(graph))
