
import sage.all as sage
from sage.all import graphs, matrix, QQ
print("sage imported")
print("graph chromatic:", graphs.PetersenGraph().chromatic_number())
print("matrix:", matrix(QQ,[[1,2],[3,4]]).det())
print("4ti2:", __import__("sage.interfaces.four_ti_2", fromlist=["four_ti_2"]).four_ti_2.graver([1,2,3]).nrows())
from sage.features.nauty import Nauty
print("nauty:", Nauty().is_present())
import igraph; print("igraph:", igraph.__version__)
import pycosat; print("pycosat:", pycosat.solve([[1,-2],[-1,2]]))
from sage.all import prime_pi; print("prime_pi:", prime_pi(10**7))
from sage.features.databases import DatabaseReflexivePolytopes
print("polytopes db:", DatabaseReflexivePolytopes().is_present())
print("OK")
