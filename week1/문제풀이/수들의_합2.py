
n, m = map(int, input().split())
a_list = list(map(int, input().split()))

right, left  = 0, 0
answer = 0
the_sum = a_list[left]

while True :
    if right == n : break

    if the_sum > m :
        the_sum -= a_list[left]
        left += 1

    elif the_sum == m :

        answer += 1

        the_sum -= a_list[left]
        left += 1

        right += 1
        if right != n :
            the_sum += a_list[right]
        else : break

    else :
        right += 1
        if right == n : break
        else : the_sum += a_list[right]

print(answer)

"""
a_list 길이가 1인 입력이 들어올 때,
while 문에 들어가기도 전에 the_sum = a_list[left] + a_list[right] 줄부터 봐봐.
"""