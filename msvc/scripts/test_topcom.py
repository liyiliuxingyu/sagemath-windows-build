
from sage.features.topcom import Topcom
print("topcom feature:", Topcom().is_present())
import subprocess
r = subprocess.run(["points2triangs","--help"], capture_output=True, text=True, input="")
print("points2triangs rc:", r.returncode)
