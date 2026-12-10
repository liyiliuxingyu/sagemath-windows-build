p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\interfaces\gap.py"
t = open(p, encoding="utf-8").read()

old = '''    gap_cmd = "gap -A"
    if SAGE_GAP_MEMORY is not None:'''
new = '''    gap_cmd = "gap -A"
    if os.name == "nt":
        # [local native-Windows port] the native GAP build has no default
        # root directory, so pass an explicit -l <root>.
        _root = os.environ.get("SAGE_GAP_ROOT")
        if not _root:
            _root = "D:/sn/winports/gap/runtime/opt/gap-4.16.1"
        gap_cmd += " -l " + _root
    if SAGE_GAP_MEMORY is not None:'''
if old in t:
    t = t.replace(old, new)
    print("gap_command patched")
else:
    print("gap_command pattern not found")

old2 = '''        self.__use_workspace_cache = use_workspace_cache
        cmd = _gap_command()'''
new2 = '''        # [local native-Windows port] the native GAP build does not support
        # SaveWorkspace (-L), so never use the workspace cache on Windows.
        self.__use_workspace_cache = use_workspace_cache and os.name != "nt"
        cmd = _gap_command()'''
if old2 in t:
    t = t.replace(old2, new2)
    print("workspace cache patched")
else:
    print("workspace cache pattern not found")

open(p, "w", encoding="utf-8", newline="\n").write(t)
