import re
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\error.c"
t = open(p, encoding="utf-8", errors="replace").read()
blocks = [
'''    fprintf(stderr, "[DBG-CEI] enter msg=%s quit=%d returnVoid=%d\\n", msg ? (char *)msg : "(null)", (int)justQuit, (int)mayReturnVoid);
    fflush(stderr);
''',
'''    fprintf(stderr, "[DBG-CEI] before CALL ErrorInner\\n");
    fflush(stderr);
''',
'''    fprintf(stderr, "[DBG-CEI] after CALL ErrorInner res=%p\\n", (void *)res);
    fflush(stderr);
''',
'''        fprintf(stderr, "[DBG-JTC] before callback depth=%d buf=%p\\n",
                (int)STATE(TryCatchDepth), (void *)STATE(ReadJmpError));
        fflush(stderr);
''',
'''        fprintf(stderr, "[DBG-JTC] after callback depth=%d buf=%p\\n",
                (int)STATE(TryCatchDepth), (void *)STATE(ReadJmpError));
        fflush(stderr);
''',
]
n = 0
for b in blocks:
    c = t.count(b)
    t = t.replace(b, "")
    n += c
open(p, "w", encoding="utf-8", newline="\n").write(t)
print("error.c removed", n, "debug blocks; leftovers:", "[DBG-" in t)

p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\trycatch.c"
t = open(p, encoding="utf-8", errors="replace").read()
b = '''    fprintf(stderr, "[DBG-THROW] before longjmp: depth=%d buf=%p rsp0=%p rsp1=%p self=%p\\n",
            depth, (void *)STATE(ReadJmpError),
            (void *)((uintptr_t *)STATE(ReadJmpError))[0],
            (void *)((uintptr_t *)STATE(ReadJmpError))[1],
            (void *)&depth);
    fflush(stderr);
'''
c = t.count(b)
t = t.replace(b, "")
open(p, "w", encoding="utf-8", newline="\n").write(t)
print("trycatch.c removed", c, "debug block; leftovers:", "[DBG-" in t)
