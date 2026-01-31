import sys
input = sys.stdin.readline

n, k = map(int,input().split())
arr = list(map(int,input().split()))

ret = []

for i in range(n-k+1):
  temp = 0
  for t in range(k):
    temp = temp + arr[i+t]
  ret.append(temp)

print(max(ret))