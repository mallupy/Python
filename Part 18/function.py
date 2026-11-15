# Functions in Python
def calculate():
    a = int(input("Enter a Number: "))
    b = int(input("Enter another Number: "))

    s = a + b
    d = a - b
    p = a * b
    q = a // b
    r = a % b
    print(f"Sum: {s}\nDifference: {d}\nProduct: {p}\nQuotient: {q}\nRemainder: {r}")

# calculate()

# # some lines of code

# calculate()

def sum(a, b):
    print(a+b)

# sum(10, 20)
# sum(b = 10, a = 20)

def greet(name="Guest"):
    print(f"Hello {name}")

# greet()

def calculate_age(year, name="Guest"):
    print(f"{name} is {2026 - year} years old...")

# calculate_age(2005, "Aswin")

def product(*args):
    p = 1
    for i in args:
        p *= i
    print(p)

# product(10, 20, 30, 40, 50)

def student(**kwargs):
    print(kwargs)

# student(name="Aswin", dept="CSE", sem=7)


def diff(a, b):
    d = a - b
    return d

# print(diff(10, 50))

def calc(a: int, b: int) -> tuple:
    s = a + b
    d = a - b
    p = a * b
    q = a // b
    r = a % b

    return s, d, p, q, r


# s, d, p, q, r = calc(50, 100)
# print(s, d, p, q, r)