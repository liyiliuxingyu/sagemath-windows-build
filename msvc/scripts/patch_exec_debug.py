p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\iostream.c"
t = open(p, encoding="utf-8").read()
needle = """    FreezeStdin = 1;
    ok = CreateProcessA(NULL, cmdline, NULL, NULL, TRUE, 0, NULL,
                        CSTR_STRING(dir), &si, &pi);"""
repl = """    FreezeStdin = 1;
    ok = CreateProcessA(NULL, cmdline, NULL, NULL, TRUE, 0, NULL,
                        CSTR_STRING(dir), &si, &pi);
    {
        FILE * dbg = fopen("D:/sn/singular-port/exec_c_debug.txt", "a");
        if (dbg) {
            fprintf(dbg, "dir=[%s] cmdline=[%s] in=%d out=%d ok=%d err=%lu\\n",
                    CSTR_STRING(dir), cmdline, (int)iin, (int)iout,
                    (int)ok, (unsigned long)GetLastError());
            fclose(dbg);
        }
    }"""
if needle in t and "exec_c_debug" not in t:
    t = t.replace(needle, repl)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("debug logging inserted")
else:
    print("needle not found or already")
