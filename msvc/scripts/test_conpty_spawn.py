from sage.interfaces.sagespawn import conpty_available, WindowsConPTYSpawn
print('available:', conpty_available())
p = WindowsConPTYSpawn(r'cmd.exe', dimensions=(30, 120))
p.sendline('echo hello-conpty')
out = ''
import time
deadline = time.time() + 20
while time.time() < deadline:
    try:
        data = p.read(4096)
    except EOFError:
        break
    if data:
        out += data
        if 'hello-conpty' in out:
            break
p.sendline('exit')
code = p.wait()
print('OUT:', out.replace(chr(27), '<ESC>')[:400])
print('EXIT:', code)
p.close()
print('CONPTY_SPAWN_OK' if 'hello-conpty' in out else 'CONPTY_SPAWN_PARTIAL')
