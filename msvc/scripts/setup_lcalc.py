import os, shutil
src = r"D:\sn\winports\pkgs\lcalc\src\lcalc-2.1.0\src\libLfunction"
b = r"D:\sn\winports\build\lcalc"
if os.path.isdir(b):
    shutil.rmtree(b)
os.makedirs(b)
for name in os.listdir(src):
    s = os.path.join(src, name)
    if os.path.isfile(s):
        shutil.copy2(s, b)
config = """/* config.h for the native-Windows MSVC build of lcalc 2.1.0 */
#define PACKAGE "lcalc"
#define PACKAGE_VERSION "2.1.0"
#define PACKAGE_STRING "lcalc 2.1.0"
#define PACKAGE_BUGREPORT "https://gitlab.com/sagemath/lcalc"
#define VERSION "2.1.0"
#define HAVE_LIBMPFR 1
#define HAVE_LIMITS_H 1
#define HAVE_MATH_H 1
#define HAVE_STDINT_H 1
#define HAVE_STDIO_H 1
#define HAVE_STDLIB_H 1
#define HAVE_STRING_H 1
#define HAVE_INTTYPES_H 1
#define HAVE_SYS_STAT_H 1
#define HAVE_SYS_TYPES_H 1
"""
open(os.path.join(b, "config.h"), "w", encoding="ascii", newline=chr(10)).write(config)
print("lcalc build tree ready:", len(os.listdir(b)))
