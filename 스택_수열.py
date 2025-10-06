n = int(input())
A = [0]*n

for i in range(n):
  A[i] = int(input())

stack = []
num = 1
result = True
answer = ''

for i in range(n):
  if A[i] >= num :
    while A[i] >= num:
      stack.append(num)
      answer += "+\n"
      num+=1
    stack.pop()
    answer += "-\n"
  else :
    k = stack.pop()
    if k > A[i]:
      print("NO")
      result = False
      break
    else:
      answer += "-\n"

if result:
  print(answer)
  
