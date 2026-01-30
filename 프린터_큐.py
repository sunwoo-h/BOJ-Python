import sys
input = sys.stdin.readline
from collections import deque # 큐 구현을 위한 덱 선언

t = int(input().strip())

for _ in range(t):
  n, m = map(int, input().split()) 
  pri = list(map(int, input().split()))

  q = deque() # 큐 선언
  for i, p in enumerate(pri):
    q.append((p, i)) # 중요도와 원래 위치 넣음

# 현재 남아있는 문서들 중요도를 내림차순 정렬
  sorted_p = sorted(pri, reverse=True) # sort() : reverse = True 줘서 내림차순 정렬
  p_idx = 0  # 다음에 출력되어야 할 중요도 위치

  printed = 0 # 출력되는 순서 저장

  while q:
    p, idx = q[0] # 젤 앞에있는거 p, idx 지정

    # 지금 출력해야할 최대 중요도와 비교
    if p == sorted_p[p_idx]: # 최대 크기와 같다면
        q.popleft() # 빼내고
        printed += 1 # 순서 +1
        p_idx += 1

        if idx == m: # idx와 m이 같다면
          print(printed)
          break
    else:
      q.rotate(-1) # 맨 앞을 뒤로 보냄 (popleft+append와 동일)


