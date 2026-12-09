## 131. T91 round 6: bootstrap workaround attempts fail; context-sensitive GAP_Initialize crash

### What was tried this round
- A plain-Python bootstrap helper (`_native_bootstrap.py`) was added that runs
  `GAP_Initialize` via ctypes inside a dedicated 128 MB-stack Python thread,
  and `sage.libs.gap` was wired to initialize through it while keeping the
  eager-init removal (lazy first-use initialization).
- Results:
  - calling the bootstrap helper from a **top-level script** works: GAP
    initializes and `GAP_EvalString` succeeds;
  - calling it **during the import of `sage.libs.gap`** crashes inside
    `GAP_Initialize`;
  - calling it from `util.initialize()` (Cython extension frame, i.e. the
    normal first-use path) crashes as well;
  - a plain-C Python extension module and module-level ctypes calls were
    already shown to work in earlier rounds.
- All bootstrap experiments were reverted; the only retained change from T91
  is the useful **lazy GAP initialization** (removed eager `initialize()` from
  `libgap.pyx`), which restores `sage.all` imports.

### Current verified state
- `import sage.libs.gap.libgap` works (no GAP init at import);
- `from sage.all import *` works (verified repeatedly, incl. factor(123456));
- full CI PASS (doctor, verify_quick, check_final 89.1 s);
- first actual GAP use (`libgap.eval`) still crashes in GAP_Initialize.

### Blocking condition (persisting since round 3)
GAP_Initialize crashes (0xC0000005) when reached from a Cython extension
frame or from the `sage.libs.gap` package import, while the same call works
from plain Python/ctypes/plain-C extension contexts.  Candidate resolutions
remain: a clean machine reboot retest; a deeper refactor so GAP is initialized
from a genuinely top-level Python entry point (e.g. a sitecustomize/launcher
hook, not during a package import); or rebuilding GAP kernel/headers with the
port toolchain.
