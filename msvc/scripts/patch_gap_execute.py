p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\iostream.c"
t = open(p, encoding="utf-8").read()

inc_old = '#include "config.h"\n'
inc_new = '''#include "config.h"

#ifdef _WIN32
#define WIN32_LEAN_AND_MEAN
#define NOMINMAX
#include <windows.h>
#include <io.h>
#include <fcntl.h>
#include <stdlib.h>
#include <string.h>
#endif
'''
if inc_old in t and "WIN32_LEAN_AND_MEAN" not in t:
    t = t.replace(inc_old, inc_new, 1)
    print("includes added")
else:
    print("include patch skipped/already")

stub = '''static Obj
FuncExecuteProcess(Obj self, Obj dir, Obj prg, Obj in, Obj out, Obj args)
{
    return Fail;
}'''

impl = '''#ifdef _WIN32

/* [local native-Windows port] Windows implementation of ExecuteProcess. */

static void SyWinCmdQuote(Char * buf, UInt bufsize, UInt * pos, const Char * arg)
{
    UInt i = 0;
    if (*pos + 3 >= bufsize)
        return;
    buf[(*pos)++] = '"';
    while (arg[i] != 0) {
        if (*pos + 3 >= bufsize)
            break;
        if (arg[i] == '"')
            buf[(*pos)++] = '\\\\';
        buf[(*pos)++] = arg[i];
        i++;
    }
    buf[(*pos)++] = '"';
    buf[*pos] = 0;
}

static HANDLE SyWinOpenNull(DWORD access)
{
    return CreateFileA("NUL", access, FILE_SHARE_READ | FILE_SHARE_WRITE,
                       NULL, OPEN_EXISTING, 0, NULL);
}

static Obj
FuncExecuteProcess(Obj self, Obj dir, Obj prg, Obj in, Obj out, Obj args)
{
    Obj    tmp;
    Int    i;
    Int    iin = GetSmallInt(SELF_NAME, in);
    Int    iout = GetSmallInt(SELF_NAME, out);
    HANDLE hin = INVALID_HANDLE_VALUE;
    HANDLE hout = INVALID_HANDLE_VALUE;
    HANDLE herr = INVALID_HANDLE_VALUE;
    HANDLE hin_tmp = INVALID_HANDLE_VALUE;
    HANDLE hout_tmp = INVALID_HANDLE_VALUE;
    STARTUPINFOA si;
    PROCESS_INFORMATION pi;
    DWORD  exitcode = (DWORD)-1;
    UInt   pos = 0;
    UInt   cmdline_size;
    Char * cmdline;
    int    fd;
    BOOL   ok;

    RequireStringRep(SELF_NAME, dir);
    RequireStringRep(SELF_NAME, prg);
    RequireSmallList(SELF_NAME, args);

    /* build the command line */
    cmdline_size = 32 + 2 * (UInt)strlen(CSTR_STRING(prg));
    for (i = 1; i <= LEN_LIST(args); i++) {
        tmp = ELM_LIST(args, i);
        RequireStringRep(SELF_NAME, tmp);
        cmdline_size += 4 + 2 * (UInt)strlen(CSTR_STRING(tmp));
    }
    cmdline = (Char *)malloc(cmdline_size);
    if (cmdline == NULL)
        return Fail;
    SyWinCmdQuote(cmdline, cmdline_size, &pos, CSTR_STRING(prg));
    for (i = 1; i <= LEN_LIST(args); i++) {
        tmp = ELM_LIST(args, i);
        cmdline[pos++] = ' ';
        SyWinCmdQuote(cmdline, cmdline_size, &pos, CSTR_STRING(tmp));
    }

    /* standard input */
    if (iin == -1) {
        hin_tmp = SyWinOpenNull(GENERIC_READ);
        hin = hin_tmp;
    }
    else {
        fd = SyBufFileno(iin);
        if (fd < 0) {
            free(cmdline);
            return Fail;
        }
        hin = (HANDLE)_get_osfhandle(fd);
    }

    /* standard output */
    if (iout == -1) {
        hout_tmp = SyWinOpenNull(GENERIC_WRITE);
        hout = hout_tmp;
    }
    else {
        fd = SyBufFileno(iout);
        if (fd < 0) {
            if (hin_tmp != INVALID_HANDLE_VALUE)
                CloseHandle(hin_tmp);
            free(cmdline);
            return Fail;
        }
        hout = (HANDLE)_get_osfhandle(fd);
    }

    if (hin == INVALID_HANDLE_VALUE || hout == INVALID_HANDLE_VALUE) {
        if (hin_tmp != INVALID_HANDLE_VALUE)
            CloseHandle(hin_tmp);
        if (hout_tmp != INVALID_HANDLE_VALUE)
            CloseHandle(hout_tmp);
        free(cmdline);
        return Fail;
    }

    herr = GetStdHandle(STD_ERROR_HANDLE);
    if (herr == NULL || herr == INVALID_HANDLE_VALUE)
        herr = hout;

    SetHandleInformation(hin, HANDLE_FLAG_INHERIT, HANDLE_FLAG_INHERIT);
    SetHandleInformation(hout, HANDLE_FLAG_INHERIT, HANDLE_FLAG_INHERIT);
    if (herr != hin && herr != hout)
        SetHandleInformation(herr, HANDLE_FLAG_INHERIT, HANDLE_FLAG_INHERIT);

    ZeroMemory(&si, sizeof(si));
    si.cb = sizeof(si);
    si.dwFlags = STARTF_USESTDHANDLES;
    si.hStdInput = hin;
    si.hStdOutput = hout;
    si.hStdError = herr;
    ZeroMemory(&pi, sizeof(pi));

    FreezeStdin = 1;
    ok = CreateProcessA(NULL, cmdline, NULL, NULL, TRUE, 0, NULL,
                        CSTR_STRING(dir), &si, &pi);
    if (ok) {
        WaitForSingleObject(pi.hProcess, INFINITE);
        GetExitCodeProcess(pi.hProcess, &exitcode);
        CloseHandle(pi.hProcess);
        CloseHandle(pi.hThread);
    }
    FreezeStdin = 0;

    if (hin_tmp != INVALID_HANDLE_VALUE)
        CloseHandle(hin_tmp);
    if (hout_tmp != INVALID_HANDLE_VALUE)
        CloseHandle(hout_tmp);
    free(cmdline);

    if (!ok)
        return Fail;
    return INTOBJ_INT((Int)exitcode);
}

#else

static Obj
FuncExecuteProcess(Obj self, Obj dir, Obj prg, Obj in, Obj out, Obj args)
{
    return Fail;
}

#endif'''

if stub in t:
    t = t.replace(stub, impl, 1)
    print("Windows ExecuteProcess implementation inserted")
else:
    print("stub pattern not found")

open(p, "w", encoding="utf-8", newline="\n").write(t)
print("iostream.c saved")
