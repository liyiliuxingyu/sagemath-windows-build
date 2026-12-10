import re
# 1) plist debug in first branches
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\plist.c"
t = open(p, encoding="utf-8", errors="replace").read()
bs = chr(92)
dbg = '        fprintf(stderr, "[DBG-ELMLEN] list=%p len=%ld pos=%ld type=%d' + bs + 'n", (void*)list, (long)LEN_PLIST(list), (long)pos, (int)TNUM_OBJ(list));' + chr(10)
old = "    if ( LEN_PLIST( list ) < pos ) {" + chr(10) + "        ErrorMayQuit(\"List Element: <list>[%d] must have an assigned value\","
# simpler: find all occurrences of the exact ErrorMayQuit-with-pos pattern following a LEN check
pat = re.compile(r"(    if \( LEN_PLIST\( list \) < pos \) \{" + re.escape(chr(10)) + r")(        ErrorMayQuit\(\"List Element: <list>\[%d\] must have an assigned value\",)")
n = 0
def repl(m):
    global n
    n += 1
    return m.group(1) + dbg + m.group(2)
t = pat.sub(repl, t)
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("plist len-branch debug inserted:", n)

# 2) remove MAPINFO from link bat
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\gap_link_exe.bat"
t = open(p, encoding="latin-1").read()
t = t.replace(' /MAPINFO:LINES', '')
open(p, "w", encoding="latin-1", newline=chr(13)+chr(10)).write(t)
print("MAPINFO removed")
