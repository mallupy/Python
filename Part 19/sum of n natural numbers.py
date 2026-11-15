# sum of n natural numbers using recursion

def sum_of_numbers(n):
    if n == 0:
        return 0
    return n + sum_of_numbers(n-1)

n = int((input("Enter a Number: ")))
print(sum_of_numbers(n))
