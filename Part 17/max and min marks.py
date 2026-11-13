# find the maximum and minimum marks of a student

d = {
    1: ("Aswin", 21, 50),
    2: ("Appu", 23, 70),
    3: ("Ammu", 20, 90),
    4: ("Achu", 17, 80),
    5: ("Akku", 19, 75)
}

min, max = 1, 1

for i in d:
    if d[min][2] > d[i][2]:
        min = i
    elif d[max][2] < d[i][2]:
        max = i

print(f"Maximum marks scored by {d[max][0]}, Marks: {d[max][2]}")
print(f"Minimum marks scored by {d[min][0]}, Marks: {d[min][2]}")


#       1           3
#       50          50
#       50          70
#       50          90
#       50          90
#       50          90