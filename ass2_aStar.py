import heapq

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('A', 1), ('C', 2), ('D', 5)],
    'C': [('A', 4), ('B', 2), ('D', 1)],
    'D': [('B', 5), ('C', 1)]
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 2,
    'D': 0
}

def a_star(start, goal):
    pq = []
    heapq.heappush(pq, (heuristic[start], 0, [start], start))  # (f, g, path, node)
    visited = set()

    while pq:
        f, g, path, node = heapq.heappop(pq)
        if node in visited:
            continue
        visited.add(node)

        if node == goal:
            return path, g

        for neighbor, cost in graph[node]:
            g_new = g + cost
            f_new = g_new + heuristic[neighbor]
            heapq.heappush(pq, (f_new, g_new, path + [neighbor], neighbor))

    return None, float('inf')


path, cost = a_star('A', 'D')
print("Most cost-effective path:", " → ".join(path))
print("Total cost:", cost)
