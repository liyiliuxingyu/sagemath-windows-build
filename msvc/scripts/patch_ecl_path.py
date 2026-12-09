p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\etc\conda\activate.d\zz_offline_tools.bat"
t = open(p, encoding="latin-1").read()
if "ecl\\Library\\bin" not in t:
    t = t.rstrip() + chr(10) + 'set "PATH=D:\\sn\\winports\\ecl\\Library\\bin;%PATH%"' + chr(10)
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("ecl Library/bin added to PATH")
else:
    print("already")
