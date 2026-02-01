import sys
input = sys.stdin.readline
from collections import deque

n, m = map(int,input().split())
maze = [list(map(int,input().strip())) for _ in range(n)]

dy = [-1, 0, 1, 0]  # 상, 우, 하, 좌
dx = [0, 1, 0, -1]

q = deque()
q.append((0,0)) # 시작점 -> 바로 튜플 넣어두 됨

while q :
  y, x = q.popleft() # front 설정과, pop 처리를 동시에 함

  for i in range(4):
    ny = y + dy[i]
    nx = x + dx[i]
  
    if 0 <= ny < n and 0 <= nx < m and maze[ny][nx] == 1: 
      maze[ny][nx] = maze[y][x] + 1
      q.append((ny, nx))

print(maze[n-1][m-1])