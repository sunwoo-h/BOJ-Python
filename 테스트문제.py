import sys
input = sys.stdin.readline

n, k = map(int, input().split())
ret1 = 0
ret2 = 0

arr = [0] * 1000

# 리스트 채우기
for i in range(1000):
	arr[i] = i + 1


arr2 = list(map(int, input().split()))

for k in arr2:
	ret1 += k

for i in range(n):
	ret2 += i + 1


ret3 = ret2 - ret1

print(ret3)



# 이렇게 풀자..
import sys
input = sys.stdin.readline

n, k = map(int, input().split())
excluded = list(map(int, input().split()))

total_sum = n * (n + 1) // 2 # 등차수열 합 공식!!!
excluded_sum = sum(excluded) # sum 함수 이용!!

print(total_sum - excluded_sum)