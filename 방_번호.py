import sys
input = sys.stdin.readline

s = input().strip()

a = [0]*10

for i in s:
  idx = int(i)
  if(idx == 6 or idx == 9):
    a[9] += 1
  else:
    a[idx] += 1

if(a[9] % 2 == 0):
  a[9] = (a[9] // 2)
else :
  a[9] = (a[9] // 2) + 1 


print(max(a))

