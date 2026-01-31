import sys
input = sys.stdin.readline

s = input().strip().upper() # upper() : 문자열을 전부 대문자로 변환 -> 어차피 대소문자 구분없으니까 변환시켜놓고 구하면 편함 이용

arr = [0] * 26

for c in s:
    arr[ord(c) - ord('A')] += 1 # ord() : 문자를 아스키코드로 바꿔줌

m = max(arr) # max(리스트) : 최대값 리턴, 

if arr.count(m) == 1:
    idx = arr.index(m) # index(값) : 값이 위치한 인덱스 리턴. 두개 이상이면 처음 idx 리턴
    print(chr(idx + ord('A'))) # chr() : 아스키코드를 문자로 변환
else:
    print("?")