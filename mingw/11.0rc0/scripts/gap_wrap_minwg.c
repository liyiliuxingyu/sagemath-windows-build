#include <windows.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <process.h>
static void get_root(char *out, size_t n) {
    char exe[MAX_PATH]; GetModuleFileNameA(NULL, exe, MAX_PATH);
    char *p = strrchr(exe, '\\'); if (p) *p = 0;
    p = strrchr(exe, '\\'); if (p) *p = 0;
    snprintf(out, n, "%s/share/gap", exe);
    for (char *s = out; *s; ++s) if (*s == '\\') *s = '/';
}
int main(int argc, char **argv) {
    char root[1024]; get_root(root, sizeof(root));
    for (int i = 1; i + 1 < argc; ++i) {
        if (strcmp(argv[i], "--systemfile") == 0 && strstr(argv[i+1], "kernel-info.g")) {
            printf("4.16.1\nx86_64-w64-mingw32-default64-kv11\n%s\n", root);
            return 0;
        }
    }
    char exe[MAX_PATH]; GetModuleFileNameA(NULL, exe, MAX_PATH);
    char *p = strrchr(exe, '\\'); if (p) strcpy(p + 1, "gap-real.exe");
    const char **a = (const char **)calloc(argc + 8, sizeof(char *)); int k = 0;
    a[k++] = exe; a[k++] = "-l"; a[k++] = root;
    for (int i = 1; i < argc; ++i) a[k++] = argv[i];
    a[k] = NULL;
    return _spawnv(_P_WAIT, exe, a);
}
