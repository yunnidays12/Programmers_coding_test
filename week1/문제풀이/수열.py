
n, k = map(int, input().split())
degree_list = list(map(int, input().split()))
the_sum = sum(degree_list[:k])
answer = the_sum

for i in range(k, n) :
    the_sum -= degree_list[i-k]
    the_sum += degree_list[i]
    if the_sum > answer : answer = the_sum

print(answer)
                