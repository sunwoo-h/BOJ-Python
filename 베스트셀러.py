import sys
input = sys.stdin.readline
from collections import Counter

n = int(input())

arr = []

for _ in range(n):
  s = input().strip()
  arr.append(s)

cnt = Counter(arr)

max_cnt = max(cnt.values()) # .values() : 모든 values 반환


candidates = [] # 결과 저장할 리스트 하나 따로 맹글어줌
for name, c in cnt.items(): # 딕.items() : key, value 반환
    if c == max_cnt:
        candidates.append(name)


print(sorted(candidates)[0]) # 여기서 정렬