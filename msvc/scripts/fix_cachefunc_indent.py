p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\misc\cachefunc.pyx"
t = open(p, encoding="utf-8").read()
old = '''                # [local native-Windows port] use a plain newline instead of
        # os.linesep so that the documented output is identical on Windows.
        file_info = "File: {} (starting at line {})".format(filename, sourcelines[1]) + "\\n"'''
new = '''                # [local native-Windows port] use a plain newline instead of
                # os.linesep so that the documented output is identical on Windows.
                file_info = "File: {} (starting at line {})".format(filename, sourcelines[1]) + "\\n"'''
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("cachefunc indentation fixed")
else:
    print("pattern not found")
