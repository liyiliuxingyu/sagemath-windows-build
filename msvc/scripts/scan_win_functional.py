
import json, traceback

results = {}
def test(name, fn):
    try:
        v = fn()
        results[name] = {"ok": True, "out": str(v)[:120]}
    except Exception as e:
        results[name] = {"ok": False, "err": type(e).__name__ + ": " + str(e)[:160]}

import sage.all as sage
from sage.all import *

x = var('x')

# external CAS
def gap_test():
    from sage.interfaces.gap import gap
    return gap('1+1')
test("gap", gap_test)

def libgap_test():
    from sage.libs.gap.libgap import libgap
    return libgap.eval('1+1')
test("libgap", libgap_test)

def maxima_test():
    from sage.interfaces.maxima import maxima
    return maxima('1+1')
test("maxima", maxima_test)

# symbolic calculus that needs maxima
test("integrate", lambda: integrate(x**2, x))
test("limit", lambda: limit(sin(x)/x, x, 0))
test("sum_oo", lambda: sum(1/x**2, x, 1, oo))
test("solve_symbolic", lambda: solve(x**2 - 2 == 0, x))
test("simplify", lambda: (sin(x)**2 + cos(x)**2).simplify())
test("diff", lambda: diff(x**3, x))

# eclib / mwrank
def e_rank():
    E = EllipticCurve([0, 0, 1, -1, 0])
    return (E.rank(), E.regulator())
test("elliptic_rank_regulator", e_rank)
def e_sat():
    E = EllipticCurve([0, 0, 1, -1, 0])
    return E.saturation([E([0,0,1])]) if hasattr(E, "saturation") else "n/a"
test("elliptic_saturation", e_sat)
def cremona():
    from sage.databases.cremona import CremonaDatabase
    return CremonaDatabase().number_of_curves(37)
test("cremona_db", cremona)

# cliquer / bliss / igraph
def chromatic():
    return graphs.PetersenGraph().chromatic_number()
test("cliquer_chromatic", chromatic)
def clique():
    return graphs.PetersenGraph().clique_number()
test("cliquer_clique", clique)
def automorphism():
    return graphs.PetersenGraph().automorphism_group().order()
test("automorphism_group", automorphism)
def canon():
    return graphs.PetersenGraph().canonical_label().edges(labels=False)[:1]
test("canonical_label", canon)

# m4rie / meataxe / givaro
def gf2e_matrix():
    F = GF(2**8)
    M = matrix(F, 3, 3, [1,2,3,4,5,6,7,8,9])
    return type(M).__name__, M.rank()
test("gf2e_dense_rank", gf2e_matrix)
def gf25_matrix():
    F = GF(25)
    M = matrix(F, 3, 3, [1,2,3,4,5,6,7,8,9])
    return type(M).__name__, M.rank()
test("gf25_dense_rank", gf25_matrix)
def gf5_element():
    F = GF(5)
    return (F(2) + F(4), F(2)**-1)
test("gf5_element", gf5_element)
def gf2_matrix():
    M = matrix(GF(2), 4, 4, [1,0,1,1, 0,1,0,1, 1,1,0,0, 0,1,1,1])
    return M.rank(), type(M).__name__
test("gf2_dense_rank", gf2_matrix)

# polyhedra
def polyhedron():
    P = Polyhedron(vertices=[[0,0],[1,0],[0,1]])
    return P.volume(), P.integral_points(), type(P.backend()).__name__
test("polyhedron", polyhedron)
def polyhedron_cdd():
    P = Polyhedron(vertices=[[0,0],[1,0],[0,1]], backend='cdd')
    return P.volume()
test("polyhedron_cdd", polyhedron_cdd)
def polyhedron_field():
    P = Polyhedron(vertices=[[0,0],[1,0],[0,1]], backend='field')
    return P.volume()
test("polyhedron_field", polyhedron_field)
def ehrhart():
    return polytopes.simplex(3).ehrhart_series()
test("ehrhart_series", ehrhart)
def lattice_points():
    P = Polyhedron(vertices=[[0,0],[2,0],[0,2]])
    return P.integral_points_count()
test("integral_points_count", lattice_points)

# pbori / sat
def pbori():
    from sage.rings.polynomial.pbori import BooleanPolynomialRing
    return BooleanPolynomialRing(3, 'x')
test("pbori", pbori)
def sat():
    from sage.sat.boolean_polynomials import solve
    B = BooleanPolynomialRing(2, 'x')
    return solve([B.gen(0)*B.gen(1)])
test("sat_solve", sat)

# fpylll / LLL / BKZ
def lll():
    M = matrix(ZZ, 3, 3, [1,0,0, 0,1,0, 0,0,1])
    return M.LLL()
test("lll", lll)
def bkz():
    from sage.modules.free_module_integer import IntegerLattice
    L = IntegerLattice(matrix(ZZ, 3, 3, [1,0,0, 0,1,0, 0,0,1]))
    return L.shortest_vector()
test("integer_lattice", bkz)
def cvxopt():
    from sage.numerical.backends.generic_backend import get_solver
    b = get_solver(solver='cvxopt')
    return "cvxopt backend"
test("cvxopt_backend", cvxopt)

# 3D plots / docs / latex
def plot3d():
    p = plot3d(lambda u,v: u*v, (0,1), (0,1))
    fn = r"D:\sn\singular-port\tmp_plot3d.png"
    p.save(fn)
    import os
    return os.path.getsize(fn)
test("plot3d_save_png", plot3d)
def latex_str():
    return latex(x**2)
test("latex_str", latex_str)
def show():
    from sage.misc.latex import have_latex
    return have_latex()
test("have_latex", show)

# ecm / factorint
def factor_hard():
    return ZZ(2**61-1).factor()
test("factor_ecm_like", factor_hard)

with open(r"D:\sn\singular-port\win_gap_tests.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=1)
for k, v in results.items():
    print(("PASS " if v["ok"] else "FAIL ") + k + (": " + v.get("out","") if v["ok"] else ": " + v["err"]))
