# **Part 1: Set Problems**



Beginner

**Level 1 – Understanding Sets**



These problems cover set creation, adding elements, removing elements, membership testing, and basic operations.

1. **Remove Duplicates**

   Write a Python program to remove duplicate elements from a list using a set.
   ```
   numbers = [1, 2, 3, 4, 2, 3, 5, 1]
   ```
   Expected output:
   ```
   {1, 2, 3, 4, 5}
   ```
2. **Unique Characters**

   Take a string from the user and find all unique characters using a set.

   Example:
   ```
   Input: programming
   Output: {'p', 'r', 'o', 'g', 'a', 'm', 'i', 'n'}
   ```
3. **Common Elements**

   Given two lists, find the common elements using sets.
   ```
   a = [1, 2, 3, 4, 5]
   b = [3, 4, 5, 6, 7]
   ```
   Expected output:
   ```
   {3, 4, 5}
   ```
4. **Unique Word Counter**

   Take a sentence as input and count the number of unique words in it.

   Example:
   ```
   Input: python is easy and python is powerful
   Output: 5
   ```
5. **Check Subset**

   Given two sets, check whether the first set is a subset of the second.
   ```
   a = {1, 2, 3}
   b = {1, 2, 3, 4, 5}
   ```
6. **Find Missing Elements**

   Given a set of numbers from 1 to 10 with some numbers missing, find the missing numbers.
   ```
   numbers = {1, 2, 4, 6, 8, 10}
   ```
   Expected output:
   ```
   {3, 5, 7, 9}
   ```



Intermediate

**Level 2 – Set Operations**



7. **Union and Intersection**

   Given two sets of student roll numbers, find:
   - Students enrolled in either course.
   - Students enrolled in both courses.
   - Students enrolled only in the first course.
   - Students enrolled only in the second course.
8. **Symmetric Difference**

   Find the elements that are present in either of two sets but not in both.
   ```
   a = {10, 20, 30, 40}
   b = {30, 40, 50, 60}
   ```
9. **Find Common Letters**

   Take two words from the user and find the common characters between them.
10. **Disjoint Sets**
	
    Write a program to check whether two sets have any common elements without using a loop.
11. **Remove Common Elements**

    Given two lists, remove all elements from the first list that are also present in the second list.
12. **Multiple List Comparison**

    Given three lists, find:
    - Elements common to all three.
    - Elements unique to the first list.
    - Elements appearing in exactly two lists.
13. **Find Duplicate Elements**

    Given a list, identify all elements that occur more than once using sets.
    ```
    numbers = [1, 2, 3, 2, 4, 5, 3, 6, 1]
    ```
14. **Anagram Checker**

    Check whether two strings are anagrams using sets.
	
    Example:
    ```
    Input: listen
    Input: silent
    Output: Anagram
    ```
    *Challenge:* First solve using sets, then think about why sets alone cannot correctly handle repeated character frequencies.



Advanced

**Level 3 – Logical Challenges**



15\. **Shopping Cart Comparison**

Two customers purchase different products. Given their shopping lists, find:

- Products purchased by both.
- Products purchased by only one customer.
- Products purchased by neither customer from a given product catalogue.

16\. **Voting System**

A list contains votes for candidates. Find the number of unique candidates and identify invalid votes using a set of valid candidates.

17\. **Attendance Tracker**

Three classes have different attendance lists. Find students who:

- Attended all three classes.
- Attended at least one class.
- Missed exactly one class.
- Attended only one class.

18\. **Pangram Checker**

Check whether a sentence contains every letter of the English alphabet at least once using a set.

Example:

```
The quick brown fox jumps over the lazy dog
Output: Pangram
```

19\. **Longest Consecutive Sequence**

Given an unsorted list of integers, find the length of the longest sequence of consecutive numbers.

```
numbers = [100, 4, 200, 1, 3, 2]
```

Expected output:

```
4
```

20\. **Set-Based Password Validator**

Check whether a password contains:

- At least one uppercase letter.
- At least one lowercase letter.
- At least one digit.
- At least one special character.

Use sets to identify the different character categories.

# **Part 2: Dictionary Problems**



Beginner

**Level 1 – Dictionary Fundamentals**



21\. **Student Details**

Create a dictionary containing a student's name, age, and marks. Allow the user to enter the values and display them.

22\. **Frequency Counter**

Count how many times each character occurs in a string.

```
text = "banana"
```

Expected output:

```
{'b': 1, 'a': 3, 'n': 2}
```

23\. **Word Frequency**

Count the frequency of every word in a sentence.

```
sentence = "python is easy python is powerful"
```

Expected output:

```
{'python': 2, 'is': 2, 'easy': 1, 'powerful': 1}
```

24\. **Dictionary Search**

Given a dictionary of students and their marks, search for a student by name and display their marks.

25\. **Maximum and Minimum Values**

Find the student with the highest and lowest marks.

```
marks = {
    "Arun": 85,
    "Rahul": 92,
    "Anu": 78,
    "Meera": 96
}
```

26\. **Invert a Dictionary**

Swap the keys and values of a dictionary.

```
data = {
    "a": 1,
    "b": 2,
    "c": 3
}
```

Expected output:

```
{1: 'a', 2: 'b', 3: 'c'}
```

27\. **Merge Dictionaries**

Merge two dictionaries into one.

```
d1 = {"a": 10, "b": 20}
d2 = {"c": 30, "d": 40}
```

28\. **Update Inventory**

Given a dictionary containing product names and quantities, update the quantity of a product based on user input.

29\. **Dictionary Comprehension**

Create a dictionary containing numbers from 1 to 10 as keys and their squares as values.

Expected output:

```
{1: 1, 2: 4, 3: 9, 4: 16, ...}
```

30\. **Find Keys with a Particular Value**

Given a dictionary of employees and their salaries, display all employees earning more than ₹30,000.



Intermediate

**Level 2 – Dictionary Logic Building**



31\. **Character Frequency Without Repetition**

Find the frequency of each character in a string, ignoring spaces and treating uppercase and lowercase letters as the same.

32\. **Sort Dictionary by Values**

Sort a dictionary of students and marks in ascending and descending order based on marks.

33\. **Second Highest Value**

Find the student who has the second-highest mark without using `sorted()`.

34\. **Merge Dictionaries with Addition**

If a key exists in both dictionaries, add their values. Otherwise, insert the new key.

```
d1 = {'a': 10, 'b': 20, 'c': 30}
d2 = {'a': 5, 'b': 15, 'd': 40}
```

Expected output:

```
{'a': 15, 'b': 35, 'c': 30, 'd': 40}
```

35\. **Group Words by Their Length**

Given a list of words, group them into a dictionary based on their length.

```
words = ["cat", "dog", "apple", "bat", "orange"]
```

Expected output:

```
{
    3: ['cat', 'dog', 'bat'],
    5: ['apple'],
    6: ['orange']
}
```

36\. **Group Students by Marks**

Given a dictionary of student names and marks, group students into:

- Excellent: 90 and above
- Good: 75–89
- Average: 50–74
- Poor: Below 50

37\. **Find Repeated Values**

Given a dictionary, find all values that appear more than once and display their corresponding keys.

38\. **Nested Dictionary**

Create a nested dictionary to store details of five students, including their name, age, marks, and department. Display the details of a student using their roll number.

39\. **Dictionary Difference**

Given two dictionaries, find:

- Keys present only in the first dictionary.
- Keys present only in the second dictionary.
- Common keys with different values.

40\. **Inventory Management**

Create a program to manage a shop's inventory using a dictionary. Implement:

- Add a product.
- Remove a product.
- Update product quantity.
- Search for a product.
- Display all products.
- Calculate the total number of items in stock.



Advanced

**Level 3 – Challenging Dictionary Problems**



41\. **Most Frequent Character**

Find the most frequently occurring character in a string. If multiple characters have the same frequency, display all of them.

42\. **Most Frequent Word**

Find the most frequently occurring word in a paragraph. Ignore punctuation and capitalization.

43\. **Flatten a Nested Dictionary**

Convert a nested dictionary into a single-level dictionary using dot-separated keys.

```
data = {
    'student': {
        'name': 'Arun',
        'marks': {
            'math': 90,
            'science': 85
        }
    }
}
```

Expected output:

```
{
    'student.name': 'Arun',
    'student.marks.math': 90,
    'student.marks.science': 85
}
```

44\. **Dictionary-Based Phonebook**

Create a phonebook application with the following features:

- Add a contact.
- Search for a contact.
- Update a contact.
- Delete a contact.
- Display all contacts.
- Search contacts by a partial name.

45\. **Find Anagrams and Group Them**

Given a list of words, group all anagrams together using dictionaries.

```
words = ["eat", "tea", "tan", "ate", "nat", "bat"]
```

Expected output:

```
[
    ['eat', 'tea', 'ate'],
    ['tan', 'nat'],
    ['bat']
]
```

46\. **Student Ranking System**

Store student names and marks in a dictionary. Display:

- First rank.
- Second rank.
- Third rank.
- Students having the same marks.

47\. **Shopping Bill Generator**

Maintain product prices in one dictionary and purchased quantities in another. Calculate the total bill and display an itemized invoice.

48\. **Nested Dictionary Analysis**

Given student records containing subject-wise marks, calculate:

- Total marks for each student.
- Average marks.
- Highest-scoring subject for each student.
- Student with the highest overall average.

49\. **Word Indexing System**

Given a paragraph, create a dictionary where each word maps to a list of positions at which it occurs.

Example:

```
Input: python is easy and python is powerful
```

Expected output:

```
{
    'python': [0, 4],
    'is': [1, 5],
    'easy': [2],
    'and': [3],
    'powerful': [6]
}
```

50\. **Mini Library Management System**

Build a library management system using dictionaries.

Each book should contain:

- Book ID
- Title
- Author
- Number of copies

Implement:

- Add books.
- Search books.
- Borrow books.
- Return books.
- Display available books.
- Find the most borrowed book.

# **Part 3: Combined Set + Dictionary Problems**

Mastery Challenge

These are particularly important because real-world Python programming often requires using both data structures together.

51\. **Unique Word Frequency**

Given a paragraph, find the frequency of each unique word using a dictionary and use a set to identify unique words.

52\. **Common Students and Their Marks**

Two classes have separate dictionaries containing student names and marks. Find:

- Students common to both classes.
- Students present only in the first class.
- Students present only in the second class.
- Students whose marks differ between classes.

53\. **Duplicate Detection System**

Given a list of email addresses, identify duplicate email addresses using sets and dictionaries. Display how many times each email occurs.

54\. **Product Sales Analysis**

Given sales records containing product names and quantities, calculate total sales per product using a dictionary and identify all products sold using a set.

55\. **Course Registration System**

Maintain a dictionary where course names are keys and sets of student names are values.

Implement:

- Register a student for a course.
- Remove a student from a course.
- Find students enrolled in multiple courses.
- Find students enrolled in only one course.
- Find the course with the highest enrollment.

56\. **Social Network Connections**

Represent users and their friends using a dictionary of sets.

```
friends = {
    'Arun': {'Rahul', 'Anu', 'Meera'},
    'Rahul': {'Arun', 'Vishnu'},
    'Anu': {'Arun', 'Meera'}
}
```

Find:

- Mutual friends between two users.
- Friends of friends.
- Users with the maximum number of friends.
- Users who have no mutual friends.

57\. **Library Book Recommendation**

Store books and their categories using dictionaries and sets. Given a user's favourite categories, recommend books belonging to those categories.

58\. **Exam Result Analysis**

Given multiple students and their subject-wise marks, use dictionaries and sets to identify:

- Students who passed every subject.
- Students who failed at least one subject.
- Subjects in which every student passed.
- Subjects in which at least one student failed.