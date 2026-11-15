# Python Functions — Cheat Sheet

## 1. What is a Function?

A **function** is a reusable block of code designed to perform a specific task.

Instead of writing the same code repeatedly, we can define a function once and call it whenever needed.

**Advantages:**
- Code reusability
- Reduces code duplication
- Makes programs easier to understand
- Improves code organization
- Easier debugging and maintenance

## 2. Creating a Function

Python uses the `def` keyword to define a function.

**Syntax:**

```python
def function_name():
    # Function body
    statements
```

**Example:**

```python
def greet():
    print("Hello, World!")

greet()
```

Output:
```text
Hello, World!
```

Here:
- `def` – Keyword used to define a function.
- `greet` – Function name.
- `()` – Parentheses for parameters.
- `:` – Marks the beginning of the function body.
- `greet()` – Function call.

## 3. Function with Parameters

Parameters are variables that receive values when a function is called.

```python
def greet(name):
    print("Hello", name)

greet("Rahul")
```

Output:
```text
Hello Rahul
```

**Parameter:** `name`

**Argument:** `"Rahul"`

Remember:
- Parameter = Variable in function definition.
- Argument = Actual value passed during function call.

## 4. Types of Function Arguments

### A. Positional Arguments

Values are assigned according to their position.

```python
def student(name, age):
    print(name, age)

student("Rahul", 20)
```

Output:
```text
Rahul 20
```

### B. Keyword Arguments

Arguments are passed using parameter names.

```python
def student(name, age):
    print(name, age)

student(age=20, name="Rahul")
```

Output:
```text
Rahul 20
```

### C. Default Arguments

A parameter is assigned a default value.

```python
def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Anu")
```

Output:
```text
Hello Guest
Hello Anu
```

### D. Variable-Length Arguments

Used when the number of arguments is not fixed.

**1. `*args`**

Accepts multiple positional arguments as a tuple.

```python
def add(*args):
    print(args)
    print(sum(args))

add(10, 20, 30, 40)
```

Output:
```text
(10, 20, 30, 40)
100
```

**2. `**kwargs`**

Accepts multiple keyword arguments as a dictionary.

```python
def student(**kwargs):
    print(kwargs)

student(name="Rahul", age=20, branch="CSE")
```

Output:
```text
{'name': 'Rahul', 'age': 20, 'branch': 'CSE'}
```

## 5. Return Statement

The `return` statement sends a result back to the function caller.

```python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
```

Output:
```text
30
```

**Difference between print() and return:**

| print() | return |
|---|---|
| Displays output | Sends value back |
| Does not return the displayed value | Can return a value |
| Mainly used for displaying | Used for further processing |

Example:

```python
def add(a, b):
    print(a + b)

x = add(10, 20)
print(x)
```

Output:
```text
30
None
```

Why `None`? Because the function doesn't explicitly return a value.

## 6. Returning Multiple Values

Python allows a function to return multiple values.

```python
def calculate(a, b):
    return a+b, a-b, a*b

x, y, z = calculate(10, 5)

print(x)
print(y)
print(z)
```

Output:
```text
15
5
50
```

Technically, Python packs these return values into a tuple.

## 7. Types of Functions in Python

### A. Built-in Functions

Functions already provided by Python.

Examples:

```python
print("Hello")
len("Python")
type(10)
max(10, 20, 30)
min(10, 20, 30)
sum([10, 20, 30])
abs(-10)
round(3.14159, 2)
```

### B. User-Defined Functions

Functions created by programmers using `def`.

```python
def square(n):
    return n*n

print(square(5))
```

Output:
```text
25
```

### C. Anonymous / Lambda Functions

Small functions created using the `lambda` keyword without a regular function name.

**Syntax:**

```python
lambda arguments: expression
```

Example:

```python
square = lambda x: x*x

print(square(5))
```

Output:
```text
25
```

Another example:

```python
add = lambda a, b: a+b

print(add(10, 20))
```

Output:
```text
30
```

## 8. Local and Global Variables

### Local Variable

A variable declared inside a function.

```python
def test():
    x = 10
    print(x)

test()
```

The variable `x` is local to the function.

### Global Variable

A variable declared outside a function.

```python
x = 100

def test():
    print(x)

test()
```

Output:
```text
100
```

### Global Keyword

Used to modify a global variable inside a function.

```python
x = 10

def change():
    global x
    x = 50

change()
print(x)
```

Output:
```text
50
```

## 9. Pass Statement

The `pass` statement acts as a placeholder when a function has no implementation yet.

```python
def my_function():
    pass
```

It prevents a syntax error from an empty function body.

## 10. Docstrings

A docstring describes what a function does.

```python
def add(a, b):
    """Returns the sum of two numbers."""
    return a+b

print(add.__doc__)
```

Output:
```text
Returns the sum of two numbers.
```

## 11. Function Type Hints

Type hints indicate the expected types of parameters and return values.

```python
def add(a: int, b: int) -> int:
    return a+b

print(add(10, 20))
```

Output:
```text
30
```

Note: Type hints do not automatically enforce types at runtime.

## 12. Important Rules to Remember

1. A function must be defined before it is called during normal program execution.
2. Function names should follow valid Python identifier rules.
3. Indentation is mandatory inside a function.
4. A function without an explicit return statement returns `None`.
5. A function can have zero or multiple parameters.
6. A function can return one or multiple values.
7. Default parameters should come after non-default parameters.
8. `*args` collects extra positional arguments into a tuple.
9. `**kwargs` collects extra keyword arguments into a dictionary.

## 13. Quick Revision Table

| Concept | Keyword / Syntax |
|---|---|
| Define function | `def` |
| Call function | `function_name()` |
| Return value | `return` |
| Default argument | `x=10` |
| Variable positional arguments | `*args` |
| Variable keyword arguments | `**kwargs` |
| Anonymous function | `lambda` |
| Recursive function | Function calling itself |
| Global variable modification | `global` |
| Placeholder | `pass` |
| Documentation | Docstring |
| Type hints | `a: int -> int` |

## 14. Practice Programs

1. Write a function to add two numbers.
2. Write a function to check whether a number is even or odd.
3. Write a function to find the largest of three numbers.
4. Write a function to calculate factorial.
5. Write a function to check whether a number is prime.
6. Write a function to reverse a string.
7. Write a function to find the sum of elements in a list.
8. Write a function using `*args` to calculate the sum of multiple numbers.
9. Write a function using `**kwargs` to display student details.

## 15. Questions to Ask Yourself

1. What is a function?
2. Which keyword is used to define a function?
3. What is the difference between parameters and arguments?
4. What is the difference between print and return?
5. What happens if a function has no return statement?
6. What are default arguments?
7. What is the difference between `*args` and `**kwargs`?
8. What is a lambda function?
10. What is the difference between local and global variables?

**Final takeaway:**

A function is a reusable block of code. We define it using `def`, pass information through arguments, and send results back using `return`.
