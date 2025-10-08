N = int(input())
A = list(map(int, input().split()))
A.sort()
M = int(input())
target_list = list(map(int,input().split()))

for i in range(M):
  find = False
  target = target_list[i]
  # 이진 탐색 시작
  start = 0
  end = len(A) - 1
  while start <= end:
    midi = int((start+end) / 2) # 중간 인덱스
    midv = A[midi] # 중앙값
    if midv > target:
      end = midi - 1 # 종료 인덱스 = 중간 인덱스 - 1
    elif midv < target:
      start = midi + 1 # 시작 인덱스 = 중간 인덱스 + 1
    else: # 찾으면 반복문 종료
      find = True
      break 
  if find:
    print(1)
  else:
    print(0)