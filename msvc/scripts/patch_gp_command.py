p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\interfaces\gp.py"
t = open(p, encoding="utf-8").read()
old = '''        Expect.__init__(self,
                        name='pari',
                        prompt='\\\\? ',
                        # --fast so the system gprc isn't read (we configure below)
                        command=f"gp --fast --emacs --quiet --stacksize {stacksize}",'''
new = '''        command = f"gp --fast --emacs --quiet --stacksize {stacksize}"
        if os.name == "nt":
            # [local native-Windows port] the conda gp.exe needs the GCC-built
            # PARI runtime; an isolated directory holds gp.exe together with
            # the matching libpari/libgcc/libwinpthread DLLs, so the MSVC
            # libpari.dll used by the Sage Cython modules stays untouched.
            _gp_exe = os.environ.get("SAGE_GP_COMMAND")
            if not _gp_exe:
                _candidate = r"D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\winports\\pari-gcc\\gp.exe"
                if os.path.isfile(_candidate):
                    _gp_exe = _candidate
            if _gp_exe:
                command = _gp_exe + command[2:]
        Expect.__init__(self,
                        name='pari',
                        prompt='\\\\? ',
                        # --fast so the system gprc isn't read (we configure below)
                        command=command,'''
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("gp.py patched")
else:
    print("pattern not found")
