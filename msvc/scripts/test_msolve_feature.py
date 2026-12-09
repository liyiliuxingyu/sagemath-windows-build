
import shutil, os
print("PATH has bin:", any('Library\\bin' in p for p in os.environ['PATH'].split(';')))
print("which msolve:", shutil.which('msolve'))
print("which gfan:", shutil.which('gfan'))
from sage.features.msolve import msolve
f = msolve()
print("present:", f.is_present())
try:
    print("abs:", f.absolute_filename())
except Exception as e:
    print("abs error:", type(e).__name__, e)
from sage.features.gfan import GfanExecutable
print("gfan present:", GfanExecutable().is_present(), GfanExecutable().absolute_filename())
