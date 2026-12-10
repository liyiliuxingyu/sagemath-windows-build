p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\src\shims.c"
t = open(p, encoding="utf-8").read()
t = t.replace("#include <windows.h>\n#include <winsock2.h>\n", "#include <winsock2.h>\n#include <windows.h>\n")
t = t.replace("int execv(const char *p, char *const a[]) { (void)p; (void)a; return -1; }\n", "")
t = t.replace("int execvp(const char *p, char *const a[]) { (void)p; (void)a; return -1; }\n", "")
t = t.replace("int gethostname(char *name, size_t len) { const char *h = \"localhost\"; if (len) { strncpy(name, h, len - 1); name[len - 1] = 0; } return 0; }\n", "")
if "mkstemp" not in t:
    t += chr(10) + '''int mkstemp(char *tmpl) {
    char *p = _mktemp(tmpl);
    if (!p) return -1;
    return _open(p, _O_CREAT | _O_RDWR | _O_BINARY, _S_IREAD | _S_IWRITE);
}
char *mkdtemp(char *tmpl) {
    if (!_mktemp(tmpl)) return NULL;
    if (_mkdir(tmpl) != 0) return NULL;
    return tmpl;
}
'''
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("shims.c adjusted")
