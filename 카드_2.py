from collections import deque
n = int(input())

A = deque(range(1, n+1))

for i in range(n):
  A[i] = i+1

while len(A) > 1:
  A.popleft()
  k = A.popleft()
  A.append(k)

print(A[0])