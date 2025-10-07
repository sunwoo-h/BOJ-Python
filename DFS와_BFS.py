from collections import deque
N, M, Start = map(int, input().split())
A = [[] for _ in range(N+1)]
visited = [False]*(N+1)

for _ in range(M): # 양방향 엣지 조건
  s,e = map(int,input().split())
  A[s].append(e)
  A[e].append(s)

for i in range(N+1): # 번호가 작은 노드부터 방문 위해 정렬
  A[i].sort()

def DFS(v): # 재귀방식 DFS
  print(v,end=' ')
  visited[v] = True
  for i in A[v]:
    if not visited[i]:
      DFS(i)

def BFS(v): # 큐 이용 BFS
  queue = deque()
  queue.append(v)
  visited[v] = True
  while queue: # 큐에 값이 있는 동안 실행
    now_Node = queue.popleft() # 선입선출(FIFO)
    print(now_Node, end=' ')
    for i in A[now_Node]:
      if not visited[i]:
        visited[i] = True
        queue.append(i)

DFS(Start)
print()
visited = [False]*(N+1) # 방문 체크 리스트 초기화
BFS(Start)
    
