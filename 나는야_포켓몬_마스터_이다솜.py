import sys
input = sys.stdin.readline

n, m = map(int,input().split())

# 양방향 매핑 -> 딕셔너리 두개 사용
d1 = dict()
d2 = dict()

for i in range(1,n+1):
  s = input().strip()
  d1[i] = s
  d2[s] = i

for j in range(m):
  m = input().strip()
  if m.isdigit(): # int인지 확인
    print(d1[int(m)]) # m은 input 때문에 string 타입이라 int로 바꿔줘야함
  else:
    print(d2[m])