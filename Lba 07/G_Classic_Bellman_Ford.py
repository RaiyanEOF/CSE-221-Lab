import sys
from collections import deque
 
input = sys.stdin.readline
 
t = int(input())
 
for i in range(t):
    n, m = map(int, input().split())
 
    adj = [[] for i in range(n + 1)]
 
    for i in range(m):
        u, v, w = map(int, input().split())
        adj[u].append((v, w))
 
    dist = [float('inf')] * (n + 1)
    visited = [False] * (n + 1)
 
    q = deque([1])
    dist[1] = 0
    visited[1] = True
 
    while q:
        u = q.popleft()
        visited[u] = False
 
        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
 
                if not visited[v]:
                    q.append(v)
                    visited[v] = True
 
    print(dist[n])
