n = int(input())
num_list = sorted(list(map(int, input().split())))

m = int(input())
wanted_num = list(map(int, input().split()))

for i in range(m) :

    left, right = 0, n-1
    ans = 0
    
    while (left <= right) :
        mid = (left + right) // 2
        
        if num_list[mid] == wanted_num[i] :
            ans = 1
            break

        elif num_list[mid] > wanted_num[i] :
            right = mid - 1

        else :
            left = mid + 1

    print(ans)