import sys
from collections import Counter
input = sys.stdin.readline

n = int(input().strip())
cards = list(map(int, input().split()))

m = int(input().strip())
queries = list(map(int, input().split()))

cnt = Counter(cards) # cnt : Counter({10: 3, 9: 0, 1: 1}) 이런식으로 저장! 개수 없는 건 0으로 저장됨!
print(' '.join(str(cnt[q]) for q in queries)) # str로 바꿔줘야 join 사용 할 수 있음