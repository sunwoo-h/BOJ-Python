import sys
from collections import deque
input = sys.stdin.readline

n = int(input().strip())
grid = [list(map(int, input().strip())) for _ in range(n)]

dy = [-1, 0, 1, 0]
dx = [0, 1, 0, -1]

def bfs(sy, sx):
    q = deque() # 큐선언
    q.append((sy, sx)) # 입력값 큐에 넣음
    grid[sy][sx] = 0  # 방문 처리
    cnt = 1

    while q:
        y, x = q.popleft() # front 설정 및 enqueue
        for d in range(4):
            ny = y + dy[d]
            nx = x + dx[d]
            if 0 <= ny < n and 0 <= nx < n and grid[ny][nx] == 1:
                grid[ny][nx] = 0  # 방문 처리
                q.append((ny, nx)) # 큐에 다시 넣음
                cnt += 1

    return cnt

sizes = []

for i in range(n):
    for j in range(n):
        if grid[i][j] == 1:
            sizes.append(bfs(i, j)) # 횟수 sizes리스트에 넣음

sizes.sort() # 오름차순 정렬한번 때려주고

print(len(sizes)) # 글자수 출력

for s in sizes: # 츌력
    print(s)