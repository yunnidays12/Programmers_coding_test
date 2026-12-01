
n, m = map(int, input().split())

A = []
B = []
answer = [[] for _ in range(n)]

for _ in range(n) :
    row = list(map(int, input().split()))
    A.append(row)

for _ in range(n) :
    row = list(map(int, input().split()))
    B.append(row)

for i in range(n) :
    for j in range(m) :
        sum_row = A[i][j] + B[i][j]
        answer[i].append(sum_row)

for i in range(n) :
    for j in range(m) :
        print(answer[i][j], end = " ")
    print()