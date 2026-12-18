
n, m = map(int, input().split())
num_list = [0] + list(map(int, input().split()))
prefix_num = [0]

for i in range(1, n+1) :
    prefix_num.append(num_list[i] + prefix_num[i-1])

for _ in range(m) :
    l, r = map(int, input().split())
    print(prefix_num[r] - prefix_num[l-1])