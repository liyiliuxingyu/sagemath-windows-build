
import json
R = {}
def chk(name, fn):
    try: R[name] = "OK: " + str(fn())[:80]
    except Exception as e: R[name] = "MISSING: " + type(e).__name__ + ": " + str(e)[:80]
# P0 leftovers
try:
    from sage.features.nauty import Nauty
    R["nauty_join"] = str(Nauty().is_present())
except Exception as e: R["nauty_join"] = "ERR " + str(e)[:80]
try:
    from sage.features.nauty import NautyExecutable
    for n in ["geng","genktreeg","genposetg"]:
        R["nauty_"+n] = str(NautyExecutable(n).is_present())
except Exception as e: R["nauty_individual"] = "ERR"
chk("python_igraph", lambda: __import__("igraph"))
chk("pycosat", lambda: __import__("pycosat"))
chk("primecountpy", lambda: __import__("primecountpy"))
try:
    from sage.features.databases import DatabaseCremona
    R["database_cremona_full"] = str(DatabaseCremona().is_present())
except Exception as e: R["database_cremona_full"] = "ERR " + str(e)[:60]
# P1 leftovers
chk("meataxe", lambda: __import__("sage.libs.meataxe"))
chk("eclib_mwrank", lambda: __import__("sage.libs.eclib.mwrank"))
chk("fpylll_LLL", lambda: __import__("sage.all", fromlist=["matrix"]).matrix(__import__("sage.all",fromlist=["ZZ"]).ZZ, [[2,0],[0,2]]).LLL())
def poly():
    from sage.all import Polyhedron
    return Polyhedron(vertices=[[0,0],[1,0],[0,1]]).volume()
chk("polyhedron_default", poly)
# done items sanity
chk("cliquer", lambda: __import__("sage.all", fromlist=["graphs"]).graphs.PetersenGraph().chromatic_number())
chk("bliss", lambda: __import__("sage.graphs.bliss", fromlist=["canonical_form"]).canonical_form)
chk("m4rie", lambda: (lambda F: __import__("sage.all",fromlist=["matrix"]).matrix(F,2,2,[1,2,3,4]).det())(__import__("sage.all",fromlist=["GF"]).GF(2**8)))
chk("4ti2", lambda: __import__("sage.interfaces.four_ti_2", fromlist=["four_ti_2"]).four_ti_2.graver([1,2,3]))
chk("integrate_sympy", lambda: __import__("sage.all", fromlist=["integrate"]).integrate(__import__("sage.all",fromlist=["x"]).x**2, __import__("sage.all",fromlist=["x"]).x))
chk("QuadraticField", lambda: __import__("sage.all", fromlist=["QuadraticField"]).QuadraticField(5))
print(json.dumps(R, indent=1))
