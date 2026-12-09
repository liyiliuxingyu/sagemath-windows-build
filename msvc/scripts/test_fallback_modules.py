from sage.misc.sage_ostools import have_program, redirection, restore_cwd
print("have_program cmd.exe:", have_program("cmd.exe"), flush=True)
print("have_program no_such_xyz:", have_program("no_such_xyz_123"), flush=True)
import os, tempfile
fd, path = tempfile.mkstemp()
os.close(fd)
try:
    with open(path, "w") as f:
        with redirection(1, f):
            print("redirected-line")
    data = open(path).read()
    print("redirection captured:", "redirected-line" in data, flush=True)
finally:
    os.unlink(path)
cwd = os.getcwd()
new = tempfile.mkdtemp()
try:
    with restore_cwd(new):
        print("cwd inside:", os.getcwd() == new, flush=True)
    print("cwd restored:", os.getcwd() == cwd, flush=True)
finally:
    os.rmdir(new)
from sage.interfaces.process import ContainChildren
print("process.ContainChildren:", ContainChildren, flush=True)
from sage.interfaces.sagespawn import SageSpawn, conpty_available, WindowsConPTYSpawn
print("sagespawn import OK; conpty:", conpty_available(), flush=True)
print("DONE", flush=True)
