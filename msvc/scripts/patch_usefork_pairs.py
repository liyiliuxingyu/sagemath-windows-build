p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\parallel\use_fork.py"
t = open(p, encoding="utf-8").read()
old = """        if not hasattr(os, "fork"):
            # [local native-Windows port] os.fork is unavailable; evaluate
            # the inputs serially in-process instead of forking workers.
            for v in inputs:
                yield f(*v[0], **v[1]) if v[1] else f(*v[0])
            return"""
new = """        if not hasattr(os, "fork"):
            # [local native-Windows port] os.fork is unavailable; evaluate
            # the inputs serially in-process instead of forking workers.
            # The caller expects ((args, kwargs), value) pairs.
            for v in inputs:
                args, kwds = v[0], v[1]
                value = f(*args, **kwds) if kwds else f(*args)
                yield (args, kwds), value
            return"""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("use_fork fallback yields pairs")
else:
    print("pattern not found")
