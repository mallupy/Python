# Python Recursion — Cheat Sheet

## 1. What is Recursion?

**Recursion** is a programming technique in which a function calls itself to solve a problem.

Instead of solving the entire problem at once, recursion breaks it into smaller versions of the same problem.

### Simple Example

```python
def hello():
    print("Hello")
    hello()

hello()
```

This function calls itself repeatedly.

⚠️ This is infinite recursion because there is no stopping condition. Eventually, Python raises a `RecursionError`.

## 2. Basic Structure of Recursion

A recursive function generally consists of two important parts:

1. **Base Case:** The condition that stops recursion.
2. **Recursive Case:** The part where the function calls itself.

### Syntax

```python
def function_name():
    if base_condition:
        return
    else:
        function_name()
```

### Example

```python
def count(n):
    if n == 0:
        return

    print(n)
    count(n-1)

count(5)
```

Output:

```text
5
4
3
2
1
```

Explanation:

- Initially, n = 5.
- The function prints 5 and calls itself with 4.
- It continues until n becomes 0.
- When n becomes 0, the function stops.

## 3. How Recursion Works

Consider:

```python
def count(n):
    if n == 0:
        return

    print(n)
    count(n-1)

count(3)
```

Execution flow:

```text
count(3)
   |
   Print 3
   |
   count(2)
      |
      Print 2
      |
      count(1)
         |
         Print 1
         |
         count(0)
            |
            Base condition reached
            |
            Return
```

This process of storing function calls is managed using the **Call Stack**.

## 4. Call Stack

A call stack is a memory structure that keeps track of active function calls.

Consider:

```python
def fun(n):
    if n == 0:
        return

    print(n)
    fun(n-1)

fun(3)
```

Function calls are pushed onto the stack:

```text
fun(3)
fun(2)
fun(1)
fun(0)
```

When the base condition is reached, function calls return in reverse order.

This is called **stack unwinding**.

## 5. Types of Recursion

### A. Direct Recursion

A function directly calls itself.

```python
def fun(n):
    if n == 0:
        return

    print(n)
    fun(n-1)

fun(5)
```

### B. Indirect Recursion

Two or more functions call each other.

```python
def fun1(n):
    if n <= 0:
        return

    print("Function 1")
    fun2(n-1)

def fun2(n):
    if n <= 0:
        return

    print("Function 2")
    fun1(n-1)

fun1(3)
```

Output:

```text
Function 1
Function 2
Function 1
```

### C. Tail Recursion

A recursive call is the final operation performed by the function.

```python
def count(n):
    if n == 0:
        return

    print(n)
    count(n-1)

count(5)
```

Note: Python does not perform tail-call optimization, so tail recursion does not eliminate stack usage.

## 6. Important Recursion Programs

### Program 1: Print Numbers from 1 to N

```python
def print_numbers(n):
    if n == 0:
        return

    print_numbers(n-1)
    print(n)

print_numbers(5)
```

Output:

```text
1
2
3
4
5
```

Notice that the print statement comes after the recursive call.

### Program 2: Print Numbers from N to 1

```python
def print_numbers(n):
    if n == 0:
        return

    print(n)
    print_numbers(n-1)

print_numbers(5)
```

Output:

```text
5
4
3
2
1
```

### Program 3: Sum of First N Natural Numbers

Formula: 1 + 2 + 3 + ... + N

```python
def sum_n(n):
    if n == 0:
        return 0

    return n + sum_n(n-1)

print(sum_n(5))
```

Output:

```text
15
```

Explanation:

```text
sum_n(5)
= 5 + sum_n(4)
= 5 + 4 + sum_n(3)
= 5 + 4 + 3 + sum_n(2)
= 5 + 4 + 3 + 2 + sum_n(1)
= 5 + 4 + 3 + 2 + 1 + sum_n(0)
= 15
```

### Program 4: Factorial Using Recursion

Factorial of a number:

5! = 5 × 4 × 3 × 2 × 1 = 120

```python
def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n-1)

print(factorial(5))
```

Output:

```text
120
```

### Program 5: Fibonacci Series

Fibonacci sequence:

0, 1, 1, 2, 3, 5, 8, 13...

Each number is the sum of the previous two numbers.

```python
def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n-1) + fibonacci(n-2)

for i in range(7):
    print(fibonacci(i), end=" ")
```

Output:

```text
0 1 1 2 3 5 8
```

Note: This simple recursive implementation is inefficient for large values of n because it repeats calculations.

### Program 6: Power of a Number

Calculate a raised to the power b.

```python
def power(a, b):
    if b == 0:
        return 1

    return a * power(a, b-1)

print(power(2, 3))
```

Output:

```text
8
```

### Program 7: Reverse a String

```python
def reverse(s):
    if len(s) == 0:
        return s

    return reverse(s[1:]) + s[0]

print(reverse("Python"))
```

Output:

```text
nohtyP
```

### Program 8: Sum of Digits

```python
def sum_digits(n):
    if n == 0:
        return 0

    return n % 10 + sum_digits(n // 10)

print(sum_digits(1234))
```

Output:

```text
10
```

Explanation:

```text
4 + 3 + 2 + 1 = 10
```

### Program 9: Check Palindrome Using Recursion

```python
def palindrome(s):
    if len(s) <= 1:
        return True

    if s[0] != s[-1]:
        return False

    return palindrome(s[1:-1])

print(palindrome("madam"))
```

Output:

```text
True
```

### Program 10: Greatest Common Divisor (GCD)

Using Euclidean algorithm:

```python
def gcd(a, b):
    if b == 0:
        return a

    return gcd(b, a % b)

print(gcd(12, 8))
```

Output:

```text
4
```

## 7. Recursion vs Iteration

Iteration means repeating a set of statements using loops.

| Feature | Recursion | Iteration |
|---|---|---|
| Definition | Function calls itself | Uses loops |
| Keywords | Function calls | for / while |
| Stopping condition | Base case | Loop condition |
| Memory | Uses call stack | Usually less memory |
| Speed | Often slower | Often faster |
| Code | Sometimes shorter | Sometimes longer |

### Example: Factorial Using Loop

```python
def factorial(n):
    result = 1

    for i in range(1, n+1):
        result *= i

    return result

print(factorial(5))
```

Output:

```text
120
```

Both approaches produce the same result.

## 8. Advantages of Recursion

1. Makes complex problems easier to break down.
2. Produces clean and readable code for suitable problems.
3. Useful for tree and graph traversal.
4. Useful for divide-and-conquer algorithms.
5. Useful for mathematical problems.

## 9. Disadvantages of Recursion

1. Uses additional memory for function calls.
2. Can be slower than iteration.
3. Incorrect base conditions can cause infinite recursion.
4. Deep recursion can cause `RecursionError`.
5. Debugging can be more difficult.

## 11. Common Mistakes

### Mistake 1: Missing Base Case

```python
def fun(n):
    print(n)
    fun(n-1)
```

This leads to infinite recursion.

### Mistake 2: Incorrect Recursive Condition

```python
def fun(n):
    if n == 0:
        return

    fun(n+1)
```

Here, n increases instead of approaching the base case.

### Mistake 3: Forgetting Return

Incorrect:

```python
def factorial(n):
    if n == 0:
        return 1

    factorial(n-1) * n
```

Correct:

```python
def factorial(n):
    if n == 0:
        return 1

    return n * factorial(n-1)
```

## 12. Practice Programs for Students

Beginner:
1. Print numbers from 1 to N.
2. Print numbers from N to 1.
3. Find the sum of N natural numbers.
4. Find factorial of a number.
5. Calculate the power of a number.

Intermediate:
6. Generate Fibonacci series.
7. Find the sum of digits.
8. Reverse a string.
9. Check whether a string is a palindrome.
10. Find the GCD of two numbers.

Advanced:
11. Find the product of digits.
12. Convert a decimal number to binary.
13. Find the maximum element in a list using recursion.
14. Implement binary search recursively.
15. Solve the Tower of Hanoi problem.

## 13. Quick Revision Questions

1. What is recursion?
2. What is a base case?
3. What is a recursive case?
4. What is a call stack?
5. What is stack unwinding?
6. What happens if there is no base condition?
7. What is direct recursion?
8. What is indirect recursion?
9. What is tail recursion?
10. What is the difference between recursion and iteration?
11. What is Python's recursion limit?
12. Can recursion return multiple values?

## 14. Important Points to Remember

- Recursion means a function calling itself.
- Every recursive solution needs a suitable stopping condition.
- The base case prevents infinite recursion.
- The call stack manages function calls.
- Recursive calls are resolved through stack unwinding.
- Python does not optimize tail recursion.
- Recursion is particularly useful in tree traversal, divide-and-conquer, and backtracking algorithms.

**Final takeaway:**

Recursion is a technique where a function solves a problem by calling itself with smaller inputs until it reaches a base condition.
