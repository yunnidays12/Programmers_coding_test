
n, x = map(int, input().split())
a_list = list(map(int, input().split()))
current = sum(a_list[:x])
max_val = current
answer = 1

for i in range(x, n) :

    current += a_list[i]-a_list[i-x]
    
    if current > max_val :
        max_val = current
        answer = 1

    elif current == max_val : answer += 1

print(max_val)
print(answer)