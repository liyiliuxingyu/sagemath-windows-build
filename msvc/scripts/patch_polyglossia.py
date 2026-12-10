p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt\Library\miktex\texmfs\install\tex\latex\polyglossia\polyglossia.sty"
t = open(p, encoding="utf-8").read()
old = """  unibidi-lua=default,
}

% load by default latex"""
new = """  unibidi-lua=default,
}

% [local native-Windows port] Old MiKTeX kernels do not execute the
% .choices:nn setter above, so define the variable with a safe default.
\\cs_if_exist:NF \\g__xpg_unibidi_str
  {
    \\str_new:N \\g__xpg_unibidi_str
    \\str_gset:Nn \\g__xpg_unibidi_str {default}
  }

% load by default latex"""
if old in t and "local native-Windows port" not in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("polyglossia.sty patched")
else:
    print("pattern not found or already patched")
