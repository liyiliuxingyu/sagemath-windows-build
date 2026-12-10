p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\misc\sage_timeit.py"
lines = open(p, encoding="utf-8").read().split(chr(10))
for i in range(len(lines) - 1):
    if lines[i].strip() == "import os" and lines[i + 1].strip() == "import sys" and not lines[i + 1].startswith(" "):
        lines[i + 1] = "        import sys"
        print("fixed indentation at line", i + 2)
        break
open(p, "w", encoding="utf-8", newline=chr(10)).write(chr(10).join(lines))
