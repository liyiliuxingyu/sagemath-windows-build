p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\gap\libgap.pyx"
t = open(p, encoding="utf-8").read()
marker = "libgap = Gap()"
if "initialize()  # [local native-Windows port]" not in t:
    idx = t.rfind(marker)
    if idx == -1:
        print("marker 'libgap = Gap()' not found")
    else:
        t = t[:idx+len(marker)] + "\n\n# [local native-Windows port] initialize GAP at import time so that kernel\n# startup diagnostics do not end up inside the first doctest example (the\n# Windows doctest capture also captures OS-level output).\ninitialize()  # [local native-Windows port]\n" + t[idx+len(marker):]
        open(p, "w", encoding="utf-8", newline="\n").write(t)
        print("eager initialize added after", marker)
else:
    print("already present")
