p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\iostream.c"
t = open(p, encoding="utf-8").read()
dbg = """    {
        FILE * dbg = fopen("D:/sn/singular-port/exec_c_debug.txt", "a");
        if (dbg) {
            fprintf(dbg, "dir=[%s] cmdline=[%s] in=%d out=%d ok=%d err=%lu\\n",
                    CSTR_STRING(dir), cmdline, (int)iin, (int)iout,
                    (int)ok, (unsigned long)GetLastError());
            fclose(dbg);
        }
    }
"""
if dbg in t:
    t = t.replace(dbg, "")
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("debug logging removed")
else:
    print("debug block not found")
