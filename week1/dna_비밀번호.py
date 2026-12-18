import sys
from collections import Counter

input = sys.stdin.readline

s, p = map(int, input().split())
dna_list = input().strip()
standard = {}
answer = 0

A, C, G, T = map(int, input().split())
standard["A"] = A
standard["C"] = C
standard["G"] = G
standard["T"] = T

cnt = Counter(dna_list[:p])

for i in standard :
    if i in cnt :
        if cnt[i] < standard[i] : break
    else :
        if standard[i] > 0 : break

else : answer = 1

for i in range(p, s) :

  cnt[dna_list[i]] += 1
  out_ch = dna_list[i-p]
  cnt[out_ch] -= 1

  for j in standard :
    if j in cnt :
        if cnt[j] < standard[j] : break
    else :
       if standard[j] > 0 : break

  else : answer += 1

print(answer)