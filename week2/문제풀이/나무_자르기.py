
import sys

input = sys.stdin.readline

n, m = map(int, input().split())
tree_list = list(map(int, input().split()))

left, right = 0, max(tree_list)
answer = []

while (left <= right) :
    mid = (left + right) // 2
    count = 0

    for tree in tree_list :
        if mid != 0 :
            if tree > mid :
                count += tree - mid
        else : count += tree

    if count < m : right = mid - 1
    else :
        answer.append(mid)
        left = mid + 1

print(max(answer))