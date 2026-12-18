
n, q = map(int, input().split())
a_list = [[0 for _ in range(n+1)]]
p_list = [[0 for _ in range(0,n+1)] for _ in range(n+1)]

for _ in range(n) :
    input_list = [0] + list(map(int, input().split()))
    a_list.append(input_list)

for i in range(1, n+1) :
    for j in range(1, n+1) :
        p_list[i][j] = (a_list[i][j] + p_list[i][j-1] + p_list[i-1][j] - a_list[i-1][j-1])

for _ in range(q) :
    r1, c1, r2, c2 = map(int, input().split())
    print(p_list[r2][c2] - p_list[r2][c1-1] - p_list[r1-1][c2] + p_list[r1-1][c1-1])