# file Handling

f = open("sample.txt", "r")
# r w a r+ w+ a+

s = f.read(10)
# s = f.readline()
# print(s)
# s = f.readline()
# print(s)
s = f.read(30)
# print(s)

# s = f.readlines()
# print(s)

print(f.tell())
f.seek(10)
print(f.tell())

f.close()


f = open("writing.txt", "w")

f.write("Hello Guyzz this's Aswin Here\n")
f.writelines(["Subscribe to Mallu. PY\n", "Like the video and share to those who want it"])

f.close()

f = open("writing.txt", "a")
f.write("\nThis's the extensions added in append mode")

f.close()

with open("sample.txt", "r") as f:
    print(f.read())