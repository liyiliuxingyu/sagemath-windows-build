
import json
R = {}
def chk(name, fn):
    try: R[name] = "OK: " + str(fn())[:100]
    except Exception as e: R[name] = "MISSING: " + type(e).__name__ + ": " + str(e)[:100]
from sage.features.nauty import Nauty, NautyExecutable
R["nauty_join"] = str(Nauty().is_present())
for n in ["geng","gentourng","genktreeg","genposetg","dreadnaut","directg","genbg","gentreeg"]:
    R["nauty_" + n] = str(NautyExecutable(n).is_present())
chk("import_igraph", lambda: __import__("igraph").__version__)
try:
    from sage.features.igraph import PythonModule
    R["sage_feature_igraph"] = str(PythonModule("igraph").is_present())
except Exception as e:
    try:
        import sage.features.standard as st
        R["sage_feature_igraph"] = "see standard"
    except Exception as e2: R["sage_feature_igraph"] = "ERR"
chk("igraph_Graph", lambda: __import__("igraph").Graph([(0,1),(1,2)]).radius())
chk("import_pycosat", lambda: __import__("pycosat").solve([[1,-2],[-1,2]]))
chk("import_primecountpy", lambda: __import__("primecountpy"))
from sage.all import prime_pi
chk("prime_pi", lambda: prime_pi(10**7))
try:
    from sage.features.databases import DatabaseCremona
    R["database_cremona_full"] = str(DatabaseCremona().is_present())
except Exception as e: R["database_cremona_full"] = "ERR " + str(e)[:80]
chk("cremona_large", lambda: __import__("sage.databases.cremona", fromlist=["CremonaDatabase"]).CremonaDatabase().number_of_curves(10000) if hasattr(__import__("sage.databases.cremona", fromlist=["CremonaDatabase"]).CremonaDatabase(), "number_of_curves") else "n/a")
try:
    from sage.features.databases import DatabaseReflexivePolytopes
    R["database_polytopes"] = str(DatabaseReflexivePolytopes().is_present())
except Exception as e: R["database_polytopes"] = "ERR " + str(e)[:80]
print(json.dumps(R, indent=1))
