p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\env.py"
t = open(p, encoding="utf-8").read()

old1 = """            except subprocess.CalledProcessError:
                if required:
                    raise
                else:
                    continue"""
new1 = """            except subprocess.CalledProcessError:
                if required and sys.platform != "win32":
                    raise
                else:
                    continue"""
assert old1 in t
t = t.replace(old1, new1, 1)

old2 = """            except pkgconfig.PackageNotFoundError:
                if required:
                    raise
                else:
                    continue"""
new2 = """            except pkgconfig.PackageNotFoundError:
                # [local native-Windows patch] many libraries are built by the
                # port without pkg-config files; treat all of them as optional
                # instead of failing cython_aliases() entirely.
                if required and sys.platform != "win32":
                    raise
                else:
                    continue"""
assert old2 in t
t = t.replace(old2, new2, 1)

old3 = "    UNAME = os.uname()"
new3 = """    if hasattr(os, "uname"):
        UNAME = os.uname()
    else:  # [local native-Windows patch] os.uname() is POSIX-only
        UNAME = (sys.platform,)"""
assert old3 in t
t = t.replace(old3, new3, 1)

open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("env.py cython_aliases patched for Windows")
