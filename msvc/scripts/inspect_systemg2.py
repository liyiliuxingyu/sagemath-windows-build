p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1\lib\system.g"
lines = open(p, encoding="utf-8").read().split("\n")
print("total lines:", len(lines))
for i in range(325, 375):
    if i < len(lines):
        print(i+1, repr(lines[i]))
