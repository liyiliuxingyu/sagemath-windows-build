p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\interfaces\maxima_lib.py"
t = open(p, encoding="utf-8").read()
needle = "from sage.env import MAXIMA_FAS, MAXIMA_PREFIX"
if "import sage.functions.other" not in t:
    t = t.replace(needle, "import sage.functions.other  # [local native-Windows patch] ensure the module attribute exists at import time" + chr(10) + needle, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("maxima_lib imports sage.functions.other")
else:
    print("already")
