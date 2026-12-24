import sys

input = sys.stdin.readline

def check(mid, buget_list, buget) :
    total = 0
    for i in buget_list :
        if i > mid : total += mid
        else : total += i
    if total > buget : return False
    else : return True

n = int(input().strip())
buget_list = sorted(list(map(int, input().split())))
buget = int(input().strip())

left, right = 0, buget_list[-1]
answer = 0

if sum(buget_list) > buget :

    while (left <= right) :

        mid = (left + right) // 2

        if check(mid, buget_list, buget) == True :
            answer = mid
            left = mid + 1

        else : right = mid - 1

    print(answer)

else : 
    print(max(buget_list))