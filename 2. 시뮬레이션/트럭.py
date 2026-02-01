import sys
input = sys.stdin.readline
from collections import deque

# n, w, L 입력받기
n, w, L = map(int,input().split())

# 트럭 정보 입력받기(큐로 구현)
trucks = deque(map(int,input().split()))

# 다리 선언
bridge = deque([0]*w) # w길이의 큐 생성
cur_weight = 0 # 현재 다리 위 총 무게
time = 0 # 소요 시간

while trucks: # 트럭 있을 떄까지 반복
  time += 1

  # 1. 한칸이동 : 다리에서 맨 앞이 내려감
  cur_weight -= bridge.popleft()

  # 2. 다음 트럭 올릴 수 있는지 확인
  if cur_weight + trucks[0] <= L:
    t = trucks.popleft()
    bridge.append(t)
    cur_weight += t
  else: # 못 올리면 0 넣음 (!!!이 생각이 중요.!!! -> 어차피 시간을 흐르니까 0 넣으면 됨)
    bridge.append(0)


# !!! 이 생각도 중요!!! 마지막 트럭이 다리 위에 남아있는 시간
# (위에서 trucks 길이만큼만 반복하고 끝나버리니까 다리 길이만큼 시간 더 필요)
time += w
print(time)
