import sys
input = sys.stdin.readline

n = int(input().strip())
cnt = 0

for _ in range(n):
  word = input().strip()
  seen = set()
  prev = None
  ok = True

  for c in word:
    if c != prev: # 이전 문자가 아닌데
      if c in seen : # 본 적 있는 문자면
        ok = False # 땡 탈락
        break
      if prev is not None: # 이전 문자가 None이 아니면 -> 본적 없는 문자면
        seen.add(prev) # seen에 넣어서 기록
      prev = c # prev에 c 넣어줌
  
  if ok:
    cnt += 1
  
print(cnt)