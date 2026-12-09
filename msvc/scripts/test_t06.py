import io
import os
import sys
import tempfile

from sage.misc.sage_ostools import have_program, restore_cwd, redirection

print("imports OK")
print("have_program('python'):", have_program('python'))
print("have_program('no_such_prog_xyz'):", have_program('no_such_prog_xyz'))

orig = os.getcwd()
with tempfile.TemporaryDirectory() as d:
    with restore_cwd(d):
        assert os.getcwd() == os.path.realpath(d) or os.getcwd() == d
        print("restore_cwd inside OK")
    assert os.getcwd() == orig
print("restore_cwd OK")

fn = os.path.join(tempfile.gettempdir(), "sage_ostools_test.txt")
with redirection(sys.stdout, open(fn, "w")):
    print("hello redirected")
with open(fn) as f:
    content = f.read()
print("redirect content:", repr(content))
assert "hello redirected" in content

import sage.misc.cython
print("sage.misc.cython imported OK")

fn2 = os.path.join(tempfile.gettempdir(), "sage_ostools_test2.txt")
with open(fn2, "w+") as f:
    r = redirection(sys.stdout, f, close=False)
    with r:
        print("Line 1")
    with r:
        print("Line 2")
    f.seek(0)
    text = f.read()
print("reusable redirection:", repr(text))
print("ALL OK")
