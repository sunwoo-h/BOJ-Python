import sys
input = sys.stdin.readline

N, M = map(int,input().split())
numbers = list(map(int,input().split()))

psum = [0] # 일단 첫번째 요소는 0으로 설정
temp = 0

# 합 배열 만들기
for i in numbers :
  temp = temp + i # temp에 임시로 저장했다가
  psum.append(temp) # append하는 논리

# 합 배열에서 구간 합 구하기
for i in range(M) : 
  s, e = map(int,input().split())
  print(psum[e] - psum[s-1])
