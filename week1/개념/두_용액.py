
INF = 9999999999
n = int(input())
a_list = sorted(map(int, input().split()))
left, right, answer = 0, n-1, INF

while (left < right) :

    current = a_list[left] + a_list[right]

    if abs(current) < answer :
        answer = abs(current)
        result = (left, right)
    
    if current < 0 : left += 1

    elif current > 0 : right -= 1
    
    else : break

print(a_list[result[0]], a_list[result[1]], sep = " ")
