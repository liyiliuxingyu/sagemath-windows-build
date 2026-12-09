
import subprocess, tempfile, os
def tryit(label, fn):
    try:
        v = fn()
        print(label, "->", str(v)[:160], flush=True)
    except Exception as ex:
        print(label, "FAILED:", type(ex).__name__, str(ex)[:160], flush=True)

from sage.features.four_ti_2 import FourTi2Executable
for n in ["hilbert","markov","graver","qsolve","rays","circuits","groebner","ppi","zsolve"]:
    tryit("feature 4ti2/" + n, lambda n=n: FourTi2Executable(n).is_present())

from sage.features.nauty import NautyExecutable, Nauty
for n in ["geng","gentourng","dreadnaut","directg","genbg","gentreeg","genktreeg","genposetg"]:
    tryit("feature nauty/" + n, lambda n=n: NautyExecutable(n).is_present())
tryit("feature nauty join", lambda: Nauty().is_present())

from sage.interfaces.four_ti_2 import FourTi2
f = FourTi2(tempfile.mkdtemp())
tryit("4ti2 dir", lambda: f.directory())
tryit("4ti2 methods", lambda: [m for m in dir(f) if not m.startswith("_")][:40])
tryit("4ti2 hilbert simple", lambda: f.hilbert([[1, 1], [1, -1]]))

# nauty usage
from sage.graphs.graph_generators import graphs
tryit("graphs.gen? ", lambda: [m for m in dir(graphs) if "geng" in m.lower()][:10])
from sage.graphs.digraph_generators import digraphs
tryit("digraphs tourn", lambda: [m for m in dir(digraphs) if "tourn" in m.lower()][:10])

# sage.all exposure
import sage.all as s
for n in ["FourTi2", "four_ti_2", "NautyExecutable"]:
    print("sage.all has", n, ":", hasattr(s, n))
print("DONE")
