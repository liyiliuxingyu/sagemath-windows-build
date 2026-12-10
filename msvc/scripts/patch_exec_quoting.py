p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\iostream.c"
t = open(p, encoding="utf-8").read()
old = """static void SyWinCmdQuote(Char * buf, UInt bufsize, UInt * pos, const Char * arg)
{
    UInt i = 0;
    if (*pos + 3 >= bufsize)
        return;
    buf[(*pos)++] = '"';"""
new = """static void SyWinCmdQuote(Char * buf, UInt bufsize, UInt * pos, const Char * arg)
{
    UInt i = 0;
    if (*pos + 3 >= bufsize)
        return;
    /* [local native-Windows port] only quote arguments which need it; cmd.exe
       misparses a quoted option such as "/C". */
    if (arg[0] != 0 && strpbrk(arg, " \\t\\"") == NULL) {
        while (arg[i] != 0) {
            if (*pos + 1 >= bufsize)
                break;
            buf[(*pos)++] = arg[i++];
        }
        buf[*pos] = 0;
        return;
    }
    buf[(*pos)++] = '"';"""
if old in t and "only quote arguments" not in t:
    t = t.replace(old, new, 1)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("smart quoting added")
else:
    print("pattern not found or already")
