# 2. 예외 처리(배열 선언시 빈배열)
import sys
input = sys.stdin.readline
N, M = map(int,input().split())
numbers = list(map(int,input().split()))

prefix_sum = [] # 빈배열 선언 가정!
temp = 0

# 합 배열 만들기
for i in numbers :
  temp = temp + i
  prefix_sum.append(temp)

# 합 배열에서 구간 합 구하기
for i in range(M) : 
  s, e = map(int,input().split())
  if s == 1: # 예외처리
	  print(prefix_sum[e-1])
  else:
    print(prefix_sum[e-1] - prefix_sum[s-2])