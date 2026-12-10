p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\misc\cachefunc.pyx"
t = open(p, encoding="utf-8").read()
old = '        file_info = "File: {} (starting at line {})".format(filename, sourcelines[1]) + os.linesep'
new = '''        # [local native-Windows port] use a plain newline instead of
        # os.linesep so that the documented output is identical on Windows.
        file_info = "File: {} (starting at line {})".format(filename, sourcelines[1]) + "\\n"'''
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("cachefunc newline patched")
else:
    print("cachefunc pattern not found")

p2 = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\parallel\use_fork.py"
t2 = open(p2, encoding="utf-8").read()
old2 = """        import os
        import sys
        import signal
        from sage.misc.persist import loads
        from sage.misc.temporary_file import tmp_dir
        dir = tmp_dir()
        timeout = self.timeout"""
new2 = """        import os
        import sys
        import signal
        from sage.misc.persist import loads
        from sage.misc.temporary_file import tmp_dir
        if not hasattr(os, "fork"):
            # [local native-Windows port] os.fork is unavailable; evaluate
            # the inputs serially in-process instead of forking workers.
            for v in inputs:
                yield f(*v[0], **v[1]) if v[1] else f(*v[0])
            return
        dir = tmp_dir()
        timeout = self.timeout"""
if old2 in t2:
    t2 = t2.replace(old2, new2)
    open(p2, "w", encoding="utf-8", newline="\n").write(t2)
    print("use_fork serial fallback patched")
else:
    print("use_fork pattern not found")
