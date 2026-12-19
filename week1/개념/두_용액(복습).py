
n = int(input())
ph_list = list(map(int, input().split()))
ph_list.sort()

left, right = 0, n-1
the_sum = 9999999999999
bst_l, bst_r = 0, n-1

while True :

    if right <= left : break
        
    compare_sum = ph_list[left] + ph_list[right]
        
    if compare_sum < 0 :
        if abs(compare_sum) < the_sum :
            the_sum = abs(compare_sum)
            bst_l, bst_r = left, right

        left += 1

    elif compare_sum == 0 :
        bst_l, bst_r = left, right
        break

    else :
        if compare_sum < the_sum :
            the_sum = compare_sum
            bst_l, bst_r = left, right
                
        right -= 1

print(ph_list[bst_l], ph_list[bst_r], sep = " ")