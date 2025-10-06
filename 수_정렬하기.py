n =int(input())
A =[0]*n

for p in range(n):
  A[p] = int(input())



for i in range(n-1):
  for j in range(n-1-i):
    if A[i] > A[j]:
      temp = A[i]
      A[i] = A[j]
      A[j] = temp
    

for k in range(n):
  print(A[k])