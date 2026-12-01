
a, b, c, d, e, f = map(int, input().split())

for x1 in range(-999, 1000) :
    for y1 in range(-999, 1000) :
        if a*x1 + b*y1 == c and d*x1 + e*y1 == f :
            answer = [x1, y1]

print(answer[0], answer[1], sep=" ")