N = int(input())
list = list(map(int,input().split()))

M = max(list)
sum = sum(list)

print(sum*100 / M / int(N))
