
import json, traceback
R = {}
def t(name, fn):
    try:
        v = fn(); R[name] = {"ok": True, "out": str(v)[:130]}
    except Exception as e:
        R[name] = {"ok": False, "err": type(e).__name__ + ": " + str(e)[:150]}

def imp(mod, *names):
    m = __import__(mod, fromlist=list(names) or [mod])
    return m

# 1 quadratic/poly/symbolic core
t("calculus.integrate", lambda: (import_("sage.calculus.functional","integrate").integrate(__import__("sage.symbolic.ring", fromlist=["SR"]).SR.var("x")**2, __import__("sage.symbolic.ring", fromlist=["SR"]).SR.var("x"))))
def import_(mod, name):
    m = __import__(mod, fromlist=[name])
    return getattr(m, name)
t("calculus.limit", lambda: import_("sage.calculus.calculus","limit")(
    __import__("sage.symbolic.ring", fromlist=["SR"]).SR.var("x"), __import__("sage.symbolic.ring", fromlist=["SR"]).SR.var("x"), 0))
t("calculus.simplify", lambda: import_("sage.symbolic.expression","Expression").simplify(
    __import__("sage.symbolic.ring", fromlist=["SR"]).SR.var("x")**2))
t("calculus.solve", lambda: import_("sage.calculus.calculus","solve")(
    __import__("sage.symbolic.ring", fromlist=["SR"]).SR.var("x")**2 - 1, __import__("sage.symbolic.ring", fromlist=["SR"]).SR.var("x")))

# 2 graphs
def g_test(fname):
    def f():
        m = __import__("sage.graphs.graph", fromlist=["Graph"])
        G = m.Graph({1:[2,3],2:[3],3:[4],4:[]})
        return getattr(G, fname)()
    return f
t("graph.chromatic_number", g_test("chromatic_number"))
t("graph.clique_number", g_test("clique_number"))
t("graph.automorphism_group", g_test("automorphism_group"))
t("graph.canonical_label", g_test("canonical_label"))
t("graph.is_isomorphic", lambda: (lambda m: m.Graph({1:[2]}).is_isomorphic(m.Graph({1:[3]})))(__import__("sage.graphs.graph", fromlist=["Graph"])))

# 3 polyhedra
def ph(backend=None):
    def f():
        m = __import__("sage.geometry.polyhedron.constructor", fromlist=["Polyhedron"])
        if backend is None:
            P = m.Polyhedron(vertices=[[0,0],[1,0],[0,1]])
        else:
            P = m.Polyhedron(vertices=[[0,0],[1,0],[0,1]], backend=backend)
        return (str(P.backend()), P.volume())
    return f
t("polyhedron.default", ph())
t("polyhedron.cdd", ph("cdd"))
t("polyhedron.field", ph("field"))
t("polyhedron.normaliz", ph("normaliz"))
t("polyhedron.ppl", ph("ppl"))
t("polytopes.ehrhart", lambda: __import__("sage.geometry.polyhedron.library", fromlist=["polytopes"]).polytopes.simplex(3).ehrhart_series())
t("polytopes.integral_points", lambda: __import__("sage.geometry.polyhedron.constructor", fromlist=["Polyhedron"]).Polyhedron(vertices=[[0,0],[2,0],[0,2]]).integral_points_count())

# 4 3D plot
def p3d():
    m = __import__("sage.plot.plot3d.plot3d", fromlist=["plot3d"])
    p = m.plot3d(lambda u,v: u*v, (0,1), (0,1))
    fn = r"D:\sn\singular-port\tmp_p3d.png"
    p.save(fn)
    import os
    return os.path.getsize(fn)
t("plot3d.save", p3d)
t("threejs.module", lambda: import_("sage.plot.plot3d.threejs", "threejs"))
t("jsmol.module", lambda: import_("sage.interfaces.jsmol", "jsmol"))

# 5 latex
t("latex.string", lambda: import_("sage.misc.latex", "latex")(__import__("sage.symbolic.ring", fromlist=["SR"]).SR.var("x")**2))
t("latex.have", lambda: import_("sage.misc.latex", "have_latex")())

# 6 boolean / sat
t("pbori", lambda: import_("sage.rings.polynomial.pbori", "BooleanPolynomialRing"))
t("sat.solve", lambda: import_("sage.sat.boolean_polynomials", "solve").solve([0]))
t("cryptominisat", lambda: __import__("sage.sat.solvers.cryptominisat"))

# 7 pari / number fields
t("pari", lambda: import_("sage.libs.pari.all", "pari")(2).is_prime())
t("number_field", lambda: import_("sage.rings.number_field.number_field", "QuadraticField")(5))
t("number_field.integral_basis", lambda: import_("sage.rings.number_field.number_field", "QuadraticField")(5).ring_of_integers().basis())

# 8 elliptic
def e_rank():
    E = import_("sage.schemes.elliptic_curves.constructor", "EllipticCurve")([0,0,1,-1,0])
    return E.rank()
t("elliptic.rank", e_rank)
def e_reg():
    E = import_("sage.schemes.elliptic_curves.constructor", "EllipticCurve")([0,0,1,-1,0])
    return E.regulator()
t("elliptic.regulator", e_reg)
def e_sat():
    E = import_("sage.schemes.elliptic_curves.constructor", "EllipticCurve")([0,0,1,-1,0])
    P = E([0,0,1])
    return E.saturation([P])
t("elliptic.saturation", e_sat)
t("cremona", lambda: import_("sage.databases.cremona", "CremonaDatabase")().number_of_curves(37))

# 9 lattices / fpylll
t("lll", lambda: __import__("sage.matrix.matrix_space", fromlist=["MatrixSpace"]).MatrixSpace(__import__("sage.rings.integer_ring", fromlist=["ZZ"]).ZZ, 3, 3)([1,0,0,0,1,0,0,0,1]).LLL())
t("integer_lattice.shortest", lambda: import_("sage.modules.free_module_integer", "IntegerLattice")(
    __import__("sage.matrix.matrix_space", fromlist=["MatrixSpace"]).MatrixSpace(__import__("sage.rings.integer_ring", fromlist=["ZZ"]).ZZ, 2, 2)([2,0,0,2])).shortest_vector())

# 10 groups (gap-dependent)
t("permgroup", lambda: import_("sage.groups.perm_gps.permgroup", "PermutationGroup"))
t("groups.direct", lambda: import_("sage.groups.perm_gps.permgroup_element", "PermutationGroupElement"))
t("gap.group", lambda: import_("sage.groups.libgap_group", "LibGAPGroup"))

# 11 coding / combinatorics / misc
t("coding", lambda: __import__("sage.coding"))
t("modular", lambda: __import__("sage.modular.all"))
t("lfunctions", lambda: __import__("sage.lfunctions.all"))

with open(r"D:\sn\singular-port\win_gap_functional2.json","w",encoding="utf-8") as f:
    json.dump(R,f,ensure_ascii=False,indent=1)
for k,v in R.items():
    print(("PASS " if v["ok"] else "FAIL ") + k + (": "+v.get("out","") if v["ok"] else ": "+v["err"]))
