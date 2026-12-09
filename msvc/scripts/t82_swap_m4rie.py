import os, shutil, glob

src_old = r"D:\sn\sage-10.10\src\sage\libs\m4rie_src\m4rie"
bak = r"D:\sn\winports\m4rie-old-backup"
new = r"D:\sn\winports\m4rie-src\m4rie-20250128\m4rie"

if not os.path.isdir(bak):
    shutil.copytree(src_old, bak)
    print("backup old m4rie ->", bak)

# copy new sources in
for f in os.listdir(new):
    p = os.path.join(new, f)
    if os.path.isfile(p):
        shutil.copy2(p, os.path.join(src_old, f))
print("copied new m4rie sources")

# keep win_compat.c from backup
wc = os.path.join(bak, "win_compat.c")
if os.path.exists(wc):
    shutil.copy2(wc, os.path.join(src_old, "win_compat.c"))
    print("restored win_compat.c")

config_h = """#ifndef M4RIE_CONFIG_H
#define M4RIE_CONFIG_H
#define HAVE_STDINT_H 1
#define HAVE_STDIO_H 1
#define HAVE_STDLIB_H 1
#define HAVE_STRING_H 1
#define HAVE_SYS_TYPES_H 1
#define STDC_HEADERS 1
#define NDEBUG 1
#define PACKAGE "m4rie"
#define PACKAGE_NAME "m4rie"
#define PACKAGE_VERSION "20250128"
#define VERSION "20250128"
#endif
"""
open(os.path.join(src_old, "config.h"), "w", encoding="ascii").write(config_h)
print("wrote config.h")

print("files now:", len([f for f in os.listdir(src_old) if os.path.isfile(os.path.join(src_old, f))]))
