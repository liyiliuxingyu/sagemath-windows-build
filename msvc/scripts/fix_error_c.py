p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\error.c"
lines = open(p, encoding="utf-8", errors="replace").read().split(chr(10))
out = []
i = 0
while i < len(lines):
    line = lines[i]
    if "[DBG-ERR]" in line:
        # skip this line and the next 2 continuation lines
        bs = chr(92)
        out.append('    fprintf(stderr, "[DBG-ERR] msg=%s caller=%p base=%p' + bs + 'n", msg,')
        out.append('            __builtin_return_address(0), (void *)GetModuleHandleA(0));')
        i += 3
        continue
    out.append(line)
    i += 1
# fix closing brace: find "Panic("ErrorMayQuit must not return");" then ensure following line is "}" placed correctly:
txt = chr(10).join(out)
txt = txt.replace('    Panic("ErrorMayQuit must not return");' + chr(10) + '}', '    Panic("ErrorMayQuit must not return");' + chr(10) + '    }' + chr(10) + '}')
open(p, "w", encoding="utf-8", newline=chr(10)).write(txt)
print("error.c fixed")
