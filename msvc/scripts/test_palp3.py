
from sage.features.palp import Palp
print("palp feature:", Palp().is_present())
import shutil
print("which poly.x:", shutil.which("poly.x"))
import subprocess
r = subprocess.run(["poly.x"], capture_output=True, text=True, input="")
print("poly.x run rc:", r.returncode, "| out:", (r.stdout or r.stderr).splitlines()[:2])
