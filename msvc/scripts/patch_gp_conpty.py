p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\interfaces\gp.py"
t = open(p, encoding="utf-8").read()
old = '''    - William Stein and David Joyner
    """

    def __init__(self, stacksize=10000000'''
new = '''    - William Stein and David Joyner
    """

    # [local native-Windows port] PARI/GP only prints its interactive prompt on
    # a terminal; use the ConPTY spawn so pexpect sees it.
    _use_conpty = True

    def __init__(self, stacksize=10000000'''
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("gp.py _use_conpty set")
else:
    print("pattern not found")
