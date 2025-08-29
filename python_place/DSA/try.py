import numpy as np
np = [10,20,30,40,50]
start = 0
end = len(np) - 1
print(end)
while(start < end):
    temp = np[start]
    np[start] = np[end]
    np[end] = temp
    start += 1
    end -= 1

print(np)