
def solution(n) :
    left, right = 0, int(n**0.5)+1

    while True :
        if left >= right : break

        mid = (left+right)//2

        if mid ** 2 >= n : right = mid

        else : left = mid + 1

    return left

n = int(input())
print(solution(n))

