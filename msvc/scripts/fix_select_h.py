import os
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\include\sys\select.h"
t = open(p, encoding="ascii").read()
t = t.replace('''#ifdef __cplusplus
extern \"C\" {
#endif
int select(int nfds, fd_set *readfds, fd_set *writefds, fd_set *exceptfds, struct timeval *timeout);
#ifdef __cplusplus
}
#endif
''', '')
open(p, "w", encoding="ascii", newline=chr(10)).write(t)
print("sys/select.h fixed")
