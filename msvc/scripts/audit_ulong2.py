import os, re
files = [
 r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\pari\gen.pyx",
 r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\pari\convert_gmp.pyx",
 r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\pari\convert_sage.pyx",
 r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\rings\finite_rings\finite_field_constructor.py",
 r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\rings\finite_rings\element_pari_ffelt.pyx",
]
for f in files:
    t = open(f, encoding="utf-8", errors="replace").read()
    print("==", os.path.basename(f))
    for i, line in enumerate(t.splitlines(), 1):
        if re.search(r"unsigned long|cdef\s+ulong|ulong\s+\w+\s*=", line):
            print("  L%d: %s" % (i, line.strip()[:150]))
