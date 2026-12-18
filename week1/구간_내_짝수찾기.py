
n, q = map(int, input().split())
a_list = [0] + list(map(int, input().split()))
p_list = [0]

for i in range(1, n+1) :
    if a_list[i] % 2 != 0 :
        p_list.append(p_list[i-1])
    else : p_list.append(p_list[i-1]+1)

for _ in range(q) :
    l, r = map(int, input().split())
    print(p_list[r] - p_list[l-1])