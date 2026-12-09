
import os, shutil
print("PATH dirs with 4ti2:", [p for p in os.environ.get("PATH","").split(os.pathsep) if "mingw" in p.lower() or "library" in p.lower()][:6])
for n in ["hilbert","markov","graver","qsolve","rays","circuits","normalform","geng","genktreeg","genposetg"]:
    print(n, "which:", shutil.which(n))
for k, v in os.environ.items():
    if "FOURTITWO" in k or "NAUTY" in k:
        print("ENV", k, "=", v)
from sage.env import SAGE_NAUTY_BINS_PREFIX, FOURTITWO_HILBERT, FOURTITWO_MARKOV
print("SAGE_NAUTY_BINS_PREFIX:", repr(SAGE_NAUTY_BINS_PREFIX), "HILBERT:", repr(FOURTITWO_HILBERT), "MARKOV:", repr(FOURTITWO_MARKOV))
