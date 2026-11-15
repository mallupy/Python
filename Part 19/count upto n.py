# program to count upto n using recursion

def count(n):
    if n == 0:
        return

    count(n-1)
    print(n)


n = int(input("Enter a Number: "))
count(n)