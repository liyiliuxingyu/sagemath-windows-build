p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\env.py"
t = open(p, encoding="utf-8").read()
old = """            except subprocess.CalledProcessError:
                if required and sys.platform != "win32":
                    raise
                else:
                    continue"""
new = """            except (subprocess.CalledProcessError, OSError):
                if required and sys.platform != "win32":
                    raise
                else:
                    continue"""
assert old in t
t = t.replace(old, new, 1)
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("OSError catch added")
