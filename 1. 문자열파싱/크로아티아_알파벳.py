import sys
input = sys.stdin.readline

s = input().strip()

arr = ["dz=", "c=", "c-", "d-", "lj", "nj", "s=", "z="]
# 순서 중요, dz=는 z=보다 먼저 처리해야 꼬이지 않음.
# dz=를 먼저 바꾸면 dz= 안의 z=가 먼저 잡히는 문제를 방지

for i in arr:
    s = s.replace(i, "*")  # 한 글자로 치환

print(len(s))