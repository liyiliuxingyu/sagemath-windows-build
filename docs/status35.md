## 35. Step 2 follow-up: functional regression suite (2026-12-05)

### Sage doctests are impossible on native Windows
`sage -t` cannot run on this port: Sage doctesting requires `os.fork`
(sage/doctest/forker.py calls `multiprocessing.set_start_method('fork',
force=True)`), which does not exist on Windows.  An attempt to run
`sage -t --long src/sage/geometry/polyhedron/` simply hangs at startup
before importing anything test-related (the doctest worker never starts).
This is an upstream design limitation, not a regression of this port.

### Replacement: extended functional regression script
D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\final_verify.py (driver run_final_verify.bat) was
extended with checks that mirror the doctests which matter for the new
features (the script asserts truthiness of every check now, and failures are
collected in a list so all checks run):

- Singular pexpect interface: feature, singular('2+3'), eval of a ring/ideal
  (y4-y appears), singular.ideal(...).groebner(), groebner_basis(
  algorithm='singular'), WindowsSpawn availability.
- PointConfiguration/triangulation: TOPCOM correctly detected as unusable,
  internal triangulation result, cube triangulate(engine='internal').
- Polyhedra (PPL default backend): cube faces/edges/vertices counts, polar
  volume 4/3, is_simplex, contains, PPL 3D simplex volume 1/6.
- Lattice polytope: polar of the 3-cross-polytope has 8 vertices.
- PPL MILP again through Sage's MixedIntegerLinearProgram.
- All previous P0/P1/P2 checks (basics, GMP/NTL/FLINT/Singular-free algebra,
  cdd/normaliz backends, gfan, latte, msolve, tdlib, pplpy).

Result: ALL CHECKS PASSED (exit code 0) after the Step 1 changes
(expect.py WindowsSpawn, point_configuration TOPCOM fallback, all.py
sage_globals, Singular CLI).  Log: D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\final_verify.log.

### Doctest-related documentation
- Sage doctest command not usable on Windows: use custom scripts (this is
  how all verification in this port was done from the start).
- The indentation-independent checks above correspond to the "needs"
  doctests for the new features; values match the upstream doctest values
  already verified in STATUS sections 27-33.
