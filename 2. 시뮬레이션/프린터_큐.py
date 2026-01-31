import sys
input = sys.stdin.readline
from collections import deque # 큐 구현을 위한 덱 선언

t = int(input().strip())

for _ in range(t):
  n, m = map(int, input().split()) 
  scores = deque(map(int, input().split())) # 덱으로 만들어서 큐로 만듬
  cnt = 0 
    
  while scores: # scores 값 다 쓸 때까지 반복
    best = max(scores) # 최댓값 저장(반복마다 갱신)
    front = scores.popleft() # 인덱스 0번 scores에서 없애고, front에 저장(반복마다 갱신)
          
    m -= 1 # 찾고자 하는 인덱스를 하나씩 줄임(오ㅐ? -> 왼쪽에서 하나씩 사라지니까)
          
    if front == best: # 젤 앞이 최댓값이면
      cnt += 1 # cnt 올림
      if m < 0: 
        print(cnt)
        break
    else: # 젤 앞이 최대값 아니면
      scores.append(front) # 뒤에 붙임
      if m < 0:
        m = len(scores) - 1