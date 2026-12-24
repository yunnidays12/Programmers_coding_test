
k, n = map(int, input().split())
lan_list = []

for _ in range(k) :
    input_len = int(input())
    lan_list.append(input_len)

left, right = 0, max(lan_list)
answer = []

while (left <= right) :
    cnt = 0
    mid = (left + right) // 2

    for lan in lan_list :
        if mid != 0 :
            cnt += lan // mid
        else :
            cnt += lan

    if cnt < n :
        right = mid - 1

    else :
        left = mid + 1
        answer.append(mid)

print(max(answer))
