import sys
sys.setrecursionlimit(10000)
input = sys.stdin.readline

n, m = map(int,input().split())
A = [[] for _ in range(n+1)] # 노드 번호 1부터 맞춰주기 위해 범위 n+1까지!
visited = [False]*(n+1) # 탐색 여부 저장 리스트

# DFS 함수 정의
def DFS(v):
  visited[v] = True
  for i in A[v]:
    if not visited[i]: # False면
      DFS(i) # 다시 DFS

# 양방향 조건
for _ in range(m):
  s, e = map(int,input().split())
  A[s].append(e)
  A[e].append(s)

count = 0

for i in range(1,n+1):
  if not visited[i]: # 아직 방문 안 했으면
    count += 1 # count 올리고
    DFS(i) # DFS 수행

print(count)