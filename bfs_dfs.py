# BFS and DFS: two ways to visit every node in a graph
from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [], 'E': [], 'F': []
}

def bfs(start):
    visited, queue = [start], deque([start])
    while queue:
        node = queue.popleft()
        for n in graph[node]:
            if n not in visited:
                visited.append(n)
                queue.append(n)
    return visited

def dfs(node, visited=None):
    if visited is None:
        visited = []
    visited.append(node)
    for n in graph[node]:
        if n not in visited:
            dfs(n, visited)
    return visited

print(bfs('A'))  # expect ['A', 'B', 'C', 'D', 'E', 'F']
print(dfs('A'))  # expect ['A', 'B', 'D', 'E', 'C', 'F']