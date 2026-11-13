# Create a dictionary containing a student's name, age, and marks. Allow the user to enter the values and display them.


d = {
    1: ("Aswin", 21, 50),
    2: ("Appu", 23, 70),
    3: ("Ammu", 20, 90),
    4: ("Achu", 17, 80),
    5: ("Akku", 19, 75)
}

r = int(input("Enter a Roll no.: "))
while r != 0:
    print(f"Roll No.: {r}\nName: {d[r][0]}\nAge: {d[r][1]}\nMarks: {d[r][2]}")
    r = int(input("Enter a Roll no.: "))