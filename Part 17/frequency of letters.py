# Count how many times each character occurs in a string.

s = "programming"
d = {}

for i in s:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

for i in d:
    print(f"No. of {i}: {d[i]}")