
n = int(input())
the_map = [[]]
for _ in range(2) :
    input_row = [0] + list(map(int, input().split()))
    the_map.append(input_row)

prefix_sum = []

for i in range(1, n+1) :
    prefix_sum.append(sum(the_map[1][1:i+1]) + sum(the_map[2][i:n+1]))

print(max(prefix_sum))