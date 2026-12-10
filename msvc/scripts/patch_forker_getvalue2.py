p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\forker.py"
lines = open(p, encoding="utf-8").read().split(chr(10))
out = []
fixed = False
i = 0
while i < len(lines):
    line = lines[i]
    if (not fixed and line.strip() == 'if not result.endswith(b"\\n"):'):
        out.append('        if self._win32:')
        out.append('            if not result.endswith("\\n"):')
        out.append('                result += "\\n"')
        out.append('            return result')
        out.append(line)
        fixed = True
        i += 1
        continue
    out.append(line)
    i += 1
open(p, "w", encoding="utf-8", newline=chr(10)).write(chr(10).join(out))
print("fixed:", fixed)
