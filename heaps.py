import heapq

h = [] # empty array
for x in [5, 3, 8, 1, 9, 2]:
    heapq.heappush(h, x) # puts it in standard heap form, basically unsorted
print(h)
out = [] # empty array
while h:
    out.append(heapq.heappop(h)) # since popping always gets the smallest value, it basically appends to an array where all elements will be sorted
print(out)


## Useful heap functions
# heapq.nlargest(3, a) # n largest in a heap
# heapq.nsmallest(3, a) # n smallest in a heap
# sorted(a)[-3:] # rather than using sorted to sort shiii