n = int(input())
A = list(map(int,input().split()))
S = [0]*n

# 삽입정렬 사용
for i in range(1,n):
  # 선택할 요소의 정보
  insert_point = i
  insert_value = A[i]
  for j in range(i-1,-1,-1): #insert_point 이전 정렬 순회
    if A[j] < A[i]:
      insert_point = j+1 # j+1 위치에 삽입
      break # break 로 반복문 빠져나옴!
    if j == 0:
      insert_point = 0
  for j in range(i, insert_point, -1):
    A[j] = A[j-1] # 삽입을 위해 삽입위치부터 i까지 한칸씩 뒤로 밀기
  A[insert_point] = insert_value # 삽입 위치에 데이터 저장
  
S[0] = A[0]

for i in range(1,n): # 합배열 만들기
  S[i] = S[i-1] + A[i]

sum = 0

for i in range(0,n):
  sum += S[i]

print(sum)