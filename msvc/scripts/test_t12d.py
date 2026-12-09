from sage.features.mcqd import Mcqd
print("mcqd feature:", Mcqd().is_present())
from sage.graphs.mcqd import mcqd
from sage.graphs.graph import Graph
G = Graph({0: [1, 2], 1: [2], 2: [], 3: [0]})
print("mcqd(G):", mcqd(G))
G2 = Graph({0: [1], 1: [2], 2: [3], 3: []})
print("mcqd(path):", mcqd(G2))
import sage.libs.braiding as br
print("braiding module import OK:", sorted(n for n in dir(br) if not n.startswith("_"))[:8])
print("MCQD_BRAIDING OK")
