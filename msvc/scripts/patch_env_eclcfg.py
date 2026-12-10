p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\env.py"
t = open(p, encoding="utf-8").read()
old = """        elif lib == 'ecl':
            try:
                # Determine ecl-specific compiler arguments using the ecl-config script"""
new = """        elif lib == 'ecl':
            if not ECL_CONFIG:
                # [local native-Windows patch] the port has no ecl-config script
                continue
            try:
                # Determine ecl-specific compiler arguments using the ecl-config script"""
if old in t and "the port has no ecl-config script" not in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("ecl-config guard added")
else:
    print("check:", old in t)
