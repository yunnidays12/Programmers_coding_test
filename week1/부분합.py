
n, s = map(int, input().split())
a_list = list(map(int, input().split()))
left, right, total = 0, 0, 0
memory = []

while True :
    if total >= s :
        memory.append(right-left)
        total -= a_list[left]
        left += 1

    elif right == n : break

    else :
        total += a_list[right]
        right += 1

if len(memory) != 0 : print(min(memory))
else : print(0)