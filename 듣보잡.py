import sys
input = sys.stdin.readline

n, m = map(int,input().split())

a = set()
b = set()

for _ in range(n):
  name1 = input().strip()
  a.add(name1)

for _ in range(m):
  name2 = input().strip()
  b.add(name2)

c = a&b

arr = sorted(c) # set은 sorted만 지원!(.sort()는 못 씀)

print(len(arr))
for s in arr:
  print(s)