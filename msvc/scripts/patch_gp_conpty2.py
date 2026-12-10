p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\interfaces\gp.py"
t = open(p, encoding="utf-8").read()
needle = "    def __init__(self, stacksize=10000000,"
print("occurrences:", t.count(needle))
if t.count(needle) == 1 and "_use_conpty" not in t:
    t = t.replace(needle, "    # [local native-Windows port] PARI/GP only prints its interactive prompt\n    # on a terminal; use the ConPTY spawn so pexpect sees the prompt.\n    _use_conpty = True\n\n" + needle)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("gp.py _use_conpty set")
else:
    print("not patched (count=%s, existing=%s)" % (t.count(needle), "_use_conpty" in t))
