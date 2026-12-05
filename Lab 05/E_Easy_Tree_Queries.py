import sys
input = sys.stdin.readline
n, r = map(int, input().split())
adj = [[] for i in range(n+1)]
 
for i in range(n-1):
    u, v = map(int, input().split())
    adj[u].append(v)
    adj[v].append(u)
 
parent = [0]*(n+1)
sub = [1]*(n+1)
stack = [r]
order = []
 
while stack:
    u = stack.pop()
    order.append(u)
    for v in adj[u]:
        if v != parent[u]:
            parent[v] = u
            stack.append(v)
 
for u in reversed(order):
    for v in adj[u]:
        if v != parent[u]:
            sub[u] += sub[v]
 
q = int(input())
for i in range(q):
    x = int(input())
    print(sub[x])
