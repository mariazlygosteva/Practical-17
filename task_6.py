def main() -> None:
    '''
    Reads a graph of cities with distances and finds the shortest path
    between two given cities using Dijkstra's algorithm.
    '''
    n = int(input())
    m = int(input())
    graph = {}

    for i in range(m):
        parts = input().split()
        if len(parts) == 3:
            a, b, d = parts
            d = int(d)
            graph.setdefault(a, {})[b] = d
            graph.setdefault(b, {})[a] = d
        else:
            start, end = parts
            break
    else:
        start, end = input().split()

    if start not in graph:
        graph[start] = {}
    if end not in graph:
        graph[end] = {}

    INF = 10**12
    dist = {city: INF for city in graph}
    dist[start] = 0
    visited = set()

    while len(visited) < len(graph):
        u = None
        min_d = INF
        for city in dist:
            if city not in visited and dist[city] < min_d:
                min_d = dist[city]
                u = city
        if u is None or u == end:
            break
        visited.add(u)
        for v, w in graph[u].items():
            if v not in visited:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w

    print(dist[end])


if __name__ == '__main__':
    main()