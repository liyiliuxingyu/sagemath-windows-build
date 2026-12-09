
from sage.features.palp import PalpExecutable
from sage.features.lrs import Lrs
print("lrs feature:", Lrs().is_present())
for name in ["poly.x","class.x","cws.x","nef.x","mori.x"]:
    try: print(name, PalpExecutable(name).is_present() if False else "n/a")
    except Exception as e: print(name, "err")
import subprocess
r = subprocess.run(["poly.x","-h"], capture_output=True, text=True, input="")
print("poly.x help head:", (r.stdout or r.stderr).splitlines()[:2])
