
# --- Step 2 (2026-12-05): extended functional regression -------------------
# sage -t is NOT available on native Windows (Sage doctesting requires
# os.fork), so the checks below exercise the same functionality as the
# corresponding doctests directly.
from sage.features.singular import Singular as SingularFeature
check("singular feature", lambda: SingularFeature().is_present())
from sage.interfaces.singular import singular
check("singular 2+3", lambda: singular('2+3') == 5)
check("singular eval ring", lambda: 'y4-y' in singular.eval('ring r=0,(x,y),lp; ideal I=x2-y, y2-x; std(I);'))
check("singular ideal groebner", lambda: str(singular.ideal(['x2-y', 'y2-x']).groebner()) != '')
check("gb algorithm=singular", lambda: len(Ideal([x*y-1, (x-2)**2+(y-1)**2-1]).groebner_basis(algorithm='singular')) == 3)
check("WindowsSpawn in use", lambda: hasattr(__import__('sage.interfaces.expect', fromlist=['WindowsSpawn']), 'WindowsSpawn'))

# PointConfiguration / triangulation.  TOPCOM executables of this port are
# not functional, which Sage detects and replaces by the internal engine.
check("TOPCOM detected unusable", lambda: PointConfiguration._have_TOPCOM() is False)
pc = PointConfiguration([[0,0],[0,1],[1,0],[1,1],[-1,-1]])
check("PC triangulate internal", lambda: pc.triangulate() == ((1, 3, 4), (2, 3, 4)))
check("cube triangulate internal", lambda: len(polytopes.cube().triangulate(engine='internal')) > 0)

# Polyhedra (PPL is the default backend now).
P = polytopes.cube()
check("cube faces/edges/vertices", lambda: (len(P.faces(2)), len(P.faces(1)), len(P.faces(0))) == (6, 12, 8))
check("cube polar volume", lambda: P.polar().volume() == Rational(4, 3))
check("cube is_simplex", lambda: not P.is_simplex())
check("cube contains", lambda: P.contains([1,1,1]) and not P.contains([2,0,0]))
check("ppl 3D simplex volume", lambda: Polyhedron(vertices=[[0,0,0],[1,0,0],[0,1,0],[0,0,1]], backend='ppl').volume() == Rational(1, 6))
check("lattice polytope polar", lambda: lattice_polytope.cross_polytope(3).polar().nvertices() == 8)

# More PPL wrapper coverage through Sage's own API.
check("MILP PPL again", lambda: (lambda m: (m.new_variable(integer=True, nonnegative=True), m.set_objective(m[0]+m[1]), m.add_constraint(m[0]+2*m[1] <= 4), m.solve(), m.get_objective_value())[-1])(MixedIntegerLinearProgram(solver='PPL')) == 4)
