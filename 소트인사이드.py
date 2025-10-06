list = list(map(int,input()))

# 선택 정렬 사용
# index 활용
for i in range(len(list)):
  M = i
  # 최댓값인 인덱스 찾기(내림차순이라), selection!
  for j in range(i+1,len(list)): 
    if list[j] > list[M]:
      M = j
  # 스왑
  if list[M] > list[i]:
    temp = list[i]
    list[i] = list[M]
    list[M] = temp

for i in list: 
  print(i, end="")