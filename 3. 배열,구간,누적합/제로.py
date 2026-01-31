import sys
input = sys.stdin.readline

k = int(input().strip()) # 정수도 습관들이자

stk = []

for _ in range(k):
  a = int(input().strip())
  if(a != 0):
    stk.append(a)
  else :
    stk.pop()

print(sum(stk))