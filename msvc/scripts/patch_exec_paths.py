p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\iostream.c"
t = open(p, encoding="utf-8").read()

helper_anchor = """static HANDLE SyWinOpenNull(DWORD access)"""
helper = """/* [local native-Windows port] cmd.exe misparses forward slashes in the
   executable path; use native backslashes for paths. */
static void SyWinNormalizePath(Char * dst, const Char * src)
{
    while (*src) {
        *dst++ = (*src == '/') ? '\\\\' : *src;
        src++;
    }
    *dst = 0;
}

static HANDLE SyWinOpenNull(DWORD access)"""
if helper_anchor in t and "SyWinNormalizePath" not in t:
    t = t.replace(helper_anchor, helper, 1)
    print("normalize helper added")

quote_old = """    SyWinCmdQuote(cmdline, cmdline_size, &pos, CSTR_STRING(prg));"""
quote_new = """    {
        UInt plen = (UInt)strlen(CSTR_STRING(prg));
        Char * prg_norm = (Char *)malloc(plen + 1);
        if (prg_norm != NULL) {
            SyWinNormalizePath(prg_norm, CSTR_STRING(prg));
            SyWinCmdQuote(cmdline, cmdline_size, &pos, prg_norm);
            free(prg_norm);
        }
        else {
            SyWinCmdQuote(cmdline, cmdline_size, &pos, CSTR_STRING(prg));
        }
    }"""
if quote_old in t and "prg_norm" not in t:
    t = t.replace(quote_old, quote_new, 1)
    print("prg normalization added")

create_old = """    FreezeStdin = 1;
    ok = CreateProcessA(NULL, cmdline, NULL, NULL, TRUE, 0, NULL,
                        CSTR_STRING(dir), &si, &pi);"""
create_new = """    {
        UInt dlen = (UInt)strlen(CSTR_STRING(dir));
        Char * dir_norm = (Char *)malloc(dlen + 1);
        const Char * dir_use = CSTR_STRING(dir);
        if (dir_norm != NULL) {
            SyWinNormalizePath(dir_norm, CSTR_STRING(dir));
            dir_use = dir_norm;
        }
        FreezeStdin = 1;
        ok = CreateProcessA(NULL, cmdline, NULL, NULL, TRUE, 0, NULL,
                            dir_use, &si, &pi);
        if (dir_norm != NULL)
            free(dir_norm);
    }"""
if create_old in t and "dir_norm" not in t:
    t = t.replace(create_old, create_new, 1)
    print("dir normalization added")

open(p, "w", encoding="utf-8", newline="\n").write(t)
print("iostream.c saved")
