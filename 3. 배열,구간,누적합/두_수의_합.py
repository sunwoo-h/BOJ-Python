import sys
input = sys.stdin.readline

n = int(input().strip())
arr = list(map(int, input().split()))
x = int(input().strip())

arr.sort()

l, r = 0, n - 1
cnt = 0

while l < r:
    s = arr[l] + arr[r]
    if s == x:
        cnt += 1
        l += 1
        r -= 1
    elif s < x:
        l += 1
    else:
        r -= 1

print(cnt)