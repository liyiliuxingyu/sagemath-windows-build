p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\interfaces\maxima_lib.py"
t = open(p, encoding="utf-8").read()
old = 'ecl_eval("(in-package :maxima)")\necl_eval("(set-locale-subdir)")\n'
new = 'ecl_eval("(in-package :maxima)")\n# [local native-Windows patch] the ECL bytecode Maxima load does not install\n# the Macsyma readtable (the #$...$ reader) by itself; do it explicitly.\nif os.name == "nt":\n    ecl_eval("(set-readtable-for-macsyma)")\necl_eval("(set-locale-subdir)")\n'
if "[local native-Windows patch] the ECL bytecode Maxima load" in t:
    print("already patched")
elif old in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("maxima_lib readtable patch applied")
else:
    print("pattern not found")
