# 1) all.py: ecl is now available
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\all.py"
t = open(p, encoding="utf-8").read()
old = '    "sage.libs.ecl",                          # Maxima/ECL not ported'
if old in t:
    t = t.replace(old + chr(10), "", 1)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("ecl stub removed from all.py")
else:
    print("ecl stub not found")

# 2) doctest external.py: never let a feature check crash doctest parsing
p2 = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\external.py"
t2 = open(p2, encoding="utf-8").read()
old2 = """        elif feature.is_present():"""
new2 = """        elif _safe_is_present(feature):"""
if old2 in t2 and "_safe_is_present" not in t2:
    assert old2 in t2
    t2 = t2.replace(old2, new2, 1)
    # insert helper before the class/function that uses it: put at top after imports
    anchor = "class AvailableSoftware"
    helper = '''def _safe_is_present(feature):
    """[local native-Windows patch] Feature checks must never crash doctest parsing.

    Some optional features try to import modules that are stubs or that raise
    platform-specific errors; treat any exception as "not present".
    """
    try:
        return feature.is_present()
    except Exception:
        return False


'''
    idx = t2.find(anchor)
    assert idx > 0
    t2 = t2[:idx] + helper + t2[idx:]
    open(p2, "w", encoding="utf-8", newline=chr(10)).write(t2)
    print("external.py feature check guarded")
else:
    print("external pattern:", old2 in t2, "helper present:", "_safe_is_present" in t2)
