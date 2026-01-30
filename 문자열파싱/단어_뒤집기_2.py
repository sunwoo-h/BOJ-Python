from sys import stdin
input = stdin.readline

S = input().strip()

tag = False

answer = []
s = []

for c in S:
    if c == '<':
        tag = True
    elif c == '>':
        tag = False
        answer.append('>')
        continue
    
    if tag:
        while s:
            answer.append(s.pop())
        answer.append(c)
    else:
        if c == ' ':
            while s:
                answer.append(s.pop())
            answer.append(' ')
        else:
            s.append(c)
while s:
    answer.append(s.pop())

print(''.join(answer))