import re
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\plist.c"
t = open(p, encoding="utf-8", errors="replace").read()
dbg = '        fprintf(stderr, "[DBG-ELM] list=%p len=%ld pos=%ld elm=%p type=%d\\n", (void*)list, (long)LEN_PLIST(list), (long)pos, (void*)elm, (int)TNUM_OBJ(list));' + chr(10)
# insert debug before the three ErrorMayQuit in ElmPlist and one in ElmvPlist
old1 = """    if ( elm == 0 ) {
        ErrorMayQuit("List Element: <list>[%d] must have an assigned value",
                     (Int)pos, 0);
    }"""
new1 = """    if ( elm == 0 ) {
        fprintf(stderr, "[DBG-ELM0] list=%p len=%ld pos=%ld type=%d\n", (void*)list, (long)LEN_PLIST(list), (long)pos, (int)TNUM_OBJ(list));
        ErrorMayQuit("List Element: <list>[%d] must have an assigned value",
                     (Int)pos, 0);
    }"""
n = t.count(old1)
t = t.replace(old1, new1)
# insert in ElmPlistDense/ElmvPlist too already covered by replace (3 occurrences of same pattern)
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("patched occurrences:", n)
