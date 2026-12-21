
n, k  = map(int, input().split())
a_seq = list(map(int, input().split()))
the_sum = 0
right = 0
answer = 0

for left in range(0, n-1) :
    while right < n and the_sum < k :
        the_sum += a_seq[right]
        right += 1

    if the_sum < k : break

    answer += n - right + 1

    the_sum -= a_seq[left]

print(answer)