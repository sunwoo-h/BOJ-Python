import sys
s = sys.stdin.readline().strip()

arr = [-1]*26

for ch in s:
  if arr[ord(ch) - ord('a')] == -1:
    arr[ord(ch) - ord('a')] = s.find(ch)



# 더 좋은 풀이 -> find와 print(*리스트) 방법 사용
s = input().strip()
print(*[s.find(chr(ord('a') + i)) for i in range(26)])



# 출력방법 1 : join 함수이용(문자열일때 유용)
print(' '.join(map(str, arr))) # 리스트라면 이런 식으로 join 써도 됨. 단, join은 문자열만 붙일 수 있음 주의

# # 출력방법 2 : 바로 출력 앞에 *를 붙이면 리스트의 요소 하나하나가 print의 개별 인자가 됨
# # 즉, arr = [1, 2, 3] 이라면
# # print(1, 2, 3) 과 동일한 의미!
# print(*arr)

# # 출력방법 3 : 반복문이용
# for k in arr:
#   print(k, end= ' ') # end : print 개행 문자 바꾸기 