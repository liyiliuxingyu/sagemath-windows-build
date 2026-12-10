## 37. TOPCOM 1.1.2 runtime fixed (gmpxx stream extraction) (2026-12-05)

### Root cause
The previous TOPCOM build (STATUS 24) linked the executables, and the
Sage feature only checked for the executable names.  In reality every
TOPCOM program failed on its first read: even the programs' own example
files (e.g. examples/cube_2.dat) produced "error while reading point
configuration" and exit code 1.

The bug was in the libgmpxx replacement used by the port:
D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\topcom\win_gmpxx_stream.cpp defined
    operator>>(std::istream&, mpq_ptr)
as
    std::string s; i >> s; mpq_set_str(q, s.c_str(), 10);
i.e. it consumed one whitespace-delimited token.  TOPCOM point lists are
written as "[[0,0,1],[1,0,1],[0,1,1],[1,1,1]]" - no whitespace inside - so
the whole rest of the line became one token, mpq_set_str() failed and the
stream state was left in a way that made Vector::read/Matrix::read fail.
(A minimal test using the same parsing code confirmed this: a matrix with 4
columns was read as 1 column before the fix.)

### Fix
- Rewrote D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\topcom\win_gmpxx_stream.cpp: the
  extraction operators now parse the numeric token character by character
  (optional sign, digits, optional '/denominator' for mpq, optional token
  for mpf) and stop exactly at the delimiter, leaving it for the next
  reader.  Output operators unchanged.
- Rebuilt objs\win_stream.obj
  (cl /nologo /c /O2 /MD /EHsc /I <env>\Library\include win_gmpxx_stream.cpp
  /Fo"objs\win_stream.obj").
- Relinked all TOPCOM programs
  (D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\topcom\relink_all.bat): for every src\*.cc with a
  mains\*.obj, link /STACK:268435456 bin\<prog>.exe mains\<prog>.obj
  objs\*.obj gmp.lib gmpxx.lib cddgmp.lib  -> 60/60 programs linked.
- Installed the 60 exes into the conda env Library\bin.

### Sage interface fixes
- point_configuration.py: the Windows branch of _TOPCOM_exec no longer skips
  the blank-line synchronisation read after the banner; the blank line is
  also produced when the child is connected through pipes, so the standard
  readline() works there too (skipping it made the first empty line look
  like EOF and _TOPCOM_exec yielded nothing).
- _have_TOPCOM now returns True (probe 'points2placingtriang
  [[0,1],[1,1]]' -> '{{0,1}}').

### Verification
- Direct: points2placingtriang < examples/cube_2.dat
  -> {{0,1,2},{1,2,3}} (exit 0); points2chiro -> chirotope output;
  points2alltriangs -> T[0,0,0] := {{0,1,2},{1,2,3}}.
- Sage:
  PointConfiguration._TOPCOM_exec('points2placingtriang', '[[0,1],[1,1]]')
  -> ['{{0,1}}'];  PointConfiguration._have_TOPCOM() -> True.
  pc = PointConfiguration([[0,0],[0,1],[1,0],[1,1],[-1,-1]])
  pc.set_engine('topcom'); pc.triangulate()
  -> (<0,1,2>, <0,1,4>, <0,2,4>, <1,2,3>)  [matches the upstream doctest]
  polytopes.cube().triangulate(engine='topcom') -> 6 tetrahedra;
  polytopes.cube().volume(engine='topcom') -> 8;
  polytopes.cuboctahedron().volume(engine='topcom') -> 20/3.
- final_verify.py now checks TOPCOM availability/exec/triangulation/volume
  (previous commit of this section: "TOPCOM detected unusable" removed).

### Note on I.groebner_basis(proof=False)
That call is not a supported Sage API (no algorithm accepts a 'proof'
argument there; on a working Singular pexpect interface it would still
raise "Option 'proof' unknown" from libsingular and then fall back to the
pexpect interface).  The real Singular pexpect interface (singular('2+3'),
singular.eval, groebner_basis(algorithm='singular')) is working - see
STATUS 34.
