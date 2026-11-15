# Python Text File Handling — Cheat Sheet

## 1. What is File Handling?

File handling is the process of creating, opening, reading, writing, updating, and closing files using a programming language.

Python provides built-in functions and methods to work with files.

### Why do we need File Handling?

- To store data permanently.
- To retrieve previously stored information.
- To update existing data.
- To share information between programs.
- To maintain records such as student details, employee details, etc.

## 2. Types of Files

There are two major categories of files:

### A. Text Files

Store data in a human-readable format.

Examples:
- `.txt`
- `.csv`
- `.py`
- `.html`

### B. Binary Files

Store data in binary format, which is not generally human-readable.

Examples:
- `.jpg`
- `.png`
- `.mp3`
- `.pdf`
- `.exe`

This session focuses on **text file handling**.

## 3. Opening a File

Python uses the `open()` function to open files.

### Syntax

```python
file = open("filename.txt", "mode")
```

Example:

```python
file = open("sample.txt", "r")
```

Here:
- `open()` – Built-in function.
- `sample.txt` – File name.
- `r` – Reading mode.
- `file` – File object.

## 4. File Opening Modes ⭐

| Mode | Description |
|---|---|
| `r` | Read a file |
| `w` | Write to a file (overwrites existing content) |
| `a` | Append content to a file |
| `x` | Create a new file; error if it exists |
| `r+` | Read and write |
| `w+` | Read and write; truncates existing content |
| `a+` | Read and append |
| `t` | Text mode (default) |
| `b` | Binary mode |

### Important Differences

**Read Mode (`r`)**

```python
f = open("sample.txt", "r")
```

- Opens an existing file for reading.
- Raises `FileNotFoundError` if the file doesn't exist.

**Write Mode (`w`)**

```python
f = open("sample.txt", "w")
```

- Creates a file if it doesn't exist.
- Deletes existing content before writing.

**Append Mode (`a`)**

```python
f = open("sample.txt", "a")
```

- Creates a file if it doesn't exist.
- Adds new content at the end.
- Preserves existing content.

**Exclusive Creation Mode (`x`)**

```python
f = open("sample.txt", "x")
```

- Creates a new file.
- Raises `FileExistsError` if the file already exists.

## 5. Writing into a File

The `write()` method writes a string into a file.

Example:

```python
f = open("sample.txt", "w")

f.write("Hello Python")
f.close()
```

The content will be stored in `sample.txt`.

### Writing Multiple Lines

```python
f = open("sample.txt", "w")

f.write("Hello Python\n")
f.write("Welcome to File Handling\n")
f.write("Learning Python")

f.close()
```

Output inside the file:

```text
Hello Python
Welcome to File Handling
Learning Python
```

**Note:** `write()` does not automatically add a newline. Use `\n` when required.

## 6. Reading from a File

Python provides three commonly used reading methods.

### A. `read()`

Reads the entire file or a specified number of characters.

```python
f = open("sample.txt", "r")

data = f.read()

print(data)

f.close()
```

To read a specific number of characters:

```python
f = open("sample.txt", "r")

print(f.read(5))

f.close()
```

This reads the first five characters.

### B. `readline()`

Reads one line at a time.

```python
f = open("sample.txt", "r")

print(f.readline())
print(f.readline())

f.close()
```

Each call reads the next line.

### C. `readlines()`

Reads all lines and returns them as a list of strings.

```python
f = open("sample.txt", "r")

data = f.readlines()

print(data)

f.close()
```

Example output:

```python
['Hello Python\n', 'Welcome to File Handling\n', 'Learning Python']
```

### Difference Between Reading Methods

| Method | Function |
|---|---|
| `read()` | Reads entire file or specified characters |
| `readline()` | Reads one line |
| `readlines()` | Reads all lines into a list |

## 7. Appending Data

The `a` mode adds content without deleting existing data.

```python
f = open("sample.txt", "a")

f.write("\nNew content added")

f.close()
```

The new content is added at the end.

## 8. Closing a File

The `close()` method closes an opened file.

```python
f = open("sample.txt", "r")

print(f.read())

f.close()
```

Why close a file?

- Releases system resources.
- Ensures buffered data is flushed.
- Prevents unnecessary open file handles.

## 9. The `with` Statement ⭐

Python provides the `with` statement to handle files automatically.

It closes the file when the block finishes, even if an exception occurs.

Example:

```python
with open("sample.txt", "r") as f:
    data = f.read()
    print(data)
```

No need to explicitly call `close()`.

**Recommended approach:** Use `with open()` whenever possible.

## 10. Important File Methods

| Method | Description |
|---|---|
| `read()` | Reads file content |
| `readline()` | Reads one line |
| `readlines()` | Reads all lines into a list |
| `write()` | Writes a string |
| `writelines()` | Writes an iterable of strings |
| `close()` | Closes the file |
| `seek()` | Changes file position |
| `tell()` | Returns current file position |
| `flush()` | Flushes buffered data |
| `truncate()` | Resizes the file |

### A. `writelines()`

Writes multiple strings into a file.

```python
lines = ["Python\n", "Java\n", "C++\n"]

with open("languages.txt", "w") as f:
    f.writelines(lines)
```

Remember: `writelines()` does not automatically insert newline characters.

### B. `tell()`

Returns the current position of the file pointer.

```python
with open("sample.txt", "r") as f:
    print(f.tell())
    f.read(5)
    print(f.tell())
```

### C. `seek()`

Moves the file pointer to a specified position.

```python
with open("sample.txt", "r") as f:
    f.seek(0)
    print(f.read())
```

### D. `truncate()`

Changes the file size.

```python
with open("sample.txt", "r+") as f:
    f.truncate(5)
```

This keeps only the first five characters.

## 11. File Pointer

A file pointer indicates the current position from which reading or writing takes place.

Example:

```python
with open("sample.txt", "r") as f:
    print(f.tell())   # 0

    f.read(5)

    print(f.tell())   # 5

    f.seek(0)

    print(f.tell())   # 0
```

Concept:

```text
Before reading:
| H e l l o   P y t h o n |
  ^
  Position 0

After reading 5 characters:
| H e l l o   P y t h o n |
            ^
            Position 5

After seek(0):
| H e l l o   P y t h o n |
  ^
  Position 0
```

## 12. Practical Programs

### Program 1: Create and Write a File

```python
with open("student.txt", "w") as f:
    f.write("Name: Rahul\n")
    f.write("Age: 20\n")
    f.write("Branch: CSE")

print("File created successfully")
```

### Program 2: Read a File

```python
with open("student.txt", "r") as f:
    print(f.read())
```

### Program 3: Count Number of Lines

```python
with open("student.txt", "r") as f:
    lines = f.readlines()

print("Number of lines:", len(lines))
```

### Program 4: Count Words in a File

```python
with open("student.txt", "r") as f:
    data = f.read()

words = data.split()

print("Word count:", len(words))
```

### Program 5: Count Characters in a File

```python
with open("student.txt", "r") as f:
    data = f.read()

print("Character count:", len(data))
```

This includes spaces and newline characters.

### Program 6: Copy Content from One File to Another

```python
with open("source.txt", "r") as f:
    data = f.read()

with open("destination.txt", "w") as f:
    f.write(data)

print("File copied successfully")
```

### Program 7: Search for a Word in a File

```python
word = "Python"

with open("sample.txt", "r") as f:
    data = f.read()

if word in data:
    print("Word found")
else:
    print("Word not found")
```

### Program 8: Count Vowels in a File

```python
with open("sample.txt", "r") as f:
    data = f.read().lower()

count = 0

for ch in data:
    if ch in "aeiou":
        count += 1

print("Number of vowels:", count)
```

## 13. Important Rules to Remember

1. `open()` is used to open files.
2. `close()` closes an opened file.
3. `read()` reads file content.
4. `write()` writes string data.
5. `w` mode overwrites existing content.
6. `a` mode preserves existing content and appends new content.
7. `r` mode requires an existing file.
8. `x` mode creates a new file only if it doesn't exist.
9. `readline()` reads one line at a time.
10. `readlines()` returns a list of lines.
11. `seek()` changes the file pointer position.
12. `tell()` returns the current file pointer position.
13. `with` automatically closes the file.
14. Use `\n` to insert a newline.
15. Text files can be opened with an explicit encoding, such as `encoding="utf-8"`.

## 14. Quick Revision Table

| Concept | Function / Method |
|---|---|
| Open file | `open()` |
| Read entire file | `read()` |
| Read one line | `readline()` |
| Read all lines | `readlines()` |
| Write content | `write()` |
| Write multiple strings | `writelines()` |
| Close file | `close()` |
| Current position | `tell()` |
| Change position | `seek()` |
| Flush buffer | `flush()` |
| Resize file | `truncate()` |
| Check existence | `os.path.exists()` |

## 15. Practice Programs

Beginner:
1. Create a text file and write your name and address.
2. Read and display the contents of a text file.
3. Append new information to an existing file.
4. Read a file line by line.
5. Count the number of lines in a file.

Intermediate:
6. Count the number of words in a file.
7. Count vowels and consonants in a file.
8. Search for a particular word in a file.
9. Copy content from one text file to another.
10. Count the number of characters in a file.

Advanced:
11. Find the most frequently occurring word in a file.
12. Display only lines containing a particular word.
13. Replace a specific word with another word in a file.
14. Merge the contents of two text files into a third file.
15. Remove blank lines from a text file.

## 16. Questions to Ask

1. What is file handling?
2. What are text files and binary files?
3. What is the purpose of `open()`?
4. What is the difference between `r`, `w`, and `a` modes?
5. What happens if we open an existing file in `w` mode?
6. What is the difference between `read()` and `readline()`?
7. What does `readlines()` return?
8. Why do we use `close()`?
9. What is the purpose of the `with` statement?
10. What is a file pointer?
11. What is the difference between `seek()` and `tell()`?
12. What is the difference between `write()` and `writelines()`?
13. What is `FileNotFoundError`?
14. What is the purpose of `\n`?
15. What is the difference between `a` and `x` modes?

**Final Takeaway:**

File handling allows Python programs to store, retrieve, and modify data permanently using files. The most important operations are opening, reading, writing, appending, and closing files.