import sys
input = sys.stdin.readline

arr = input().strip().split('-')

# 처음은 무조건 양수 값이니까 더하기
result = sum(map(int, arr[0].split('+'))) # sum(iterable): iterable은 리스트, set, map객체 모두 가능


for i in arr[1:]: # 인덱스 1부터 시작, 리스트 끝까지
  result -= sum(map(int, i.split('+')))


print(result)