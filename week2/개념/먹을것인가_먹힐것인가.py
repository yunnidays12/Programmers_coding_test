from bisect import bisect_left

t = int(input())

for _ in range(t) :

    n, m = map(int, input().split())
    A = list(map(int, input().split()))
    B = sorted(list(map(int, input().split())))
    answer = 0

    def bisect(hi, b_list) :
        return bisect_left(b_list, hi)

    for a in A :
        answer += bisect(a, B)

    print(answer)