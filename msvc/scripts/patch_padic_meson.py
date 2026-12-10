p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\rings\padics\meson.build"
t = open(p, encoding="utf-8").read()
old = """  elif name == 'padic_relaxed_element'
    deps += [flint]
    if is_windows
      # error C2143: syntax error: missing ')' before '*'
      continue
    endif"""
new = """  elif name == 'padic_relaxed_element'
    deps += [flint]
    # [local native-Windows patch] attempt to build on Windows; the historic
    # C2143 problem is investigated separately."""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("padic relaxed Windows skip removed")
else:
    print("pattern not found")
