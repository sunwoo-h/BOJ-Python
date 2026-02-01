import sys
from collections import deque
input = sys.stdin.readline

n, m = map(int, input().split())
targets = list(map(int, input().split()))

q = deque(range(1, n + 1)) # !! 이런 식으로 초기화 하는 법 익히기!!!
cnt = 0

for target in targets:
    while q[0] != target: # !! 찾을 때까지 계속 돌려야됨 !!
        idx = q.index(target)
        # 왼쪽으로 돌리는 게 빠르면 left rotate
        if idx <= len(q) // 2: # 인덱스 번호가 전체 길이 / 2 보다 작은경우
            q.append(q.popleft())
            cnt += 1
        else:
            q.appendleft(q.pop())
            cnt += 1
    q.popleft()  # target 제거

print(cnt)