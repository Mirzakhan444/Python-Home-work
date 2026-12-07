with open(
"sample.txt",
"r",
encoding="utf-8"
) as file:
 print(file.tell())
data = file.read(5)
print(data)
print(file.tell())