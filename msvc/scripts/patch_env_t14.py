p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\etc\conda\activate.d\zz_offline_tools.bat"
t = open(p, encoding="latin-1").read()
add = ""
if "winports\\ffmpeg" not in t:
    add += "set \"PATH=D:\\sn\\winports\\ffmpeg\\Library\\bin;D:\\sn\\winports\\imagemagick\\Library\\bin;%PATH%\"" + chr(10)
if "JMOL_DIR" not in t:
    add += "set \"JMOL_DIR=D:\\sn\\winports\\jmol\\Library\\share\\jmol\"" + chr(10)
if add:
    t = t.rstrip() + chr(10) + "@REM [STATUS 57] T14 optional components" + chr(10) + add
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("activate.d updated")
else:
    print("already")
