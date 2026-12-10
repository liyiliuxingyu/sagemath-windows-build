## 141. T94 completed: CPython 3.13 / 3.14 wheels published

### Result
Release **wheel-multiabi-2026-12-10**:
https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/wheel-multiabi-2026-12-10

| wheel | Python | size | SHA-256 |
|---|---|---|---|
| cp312 | 3.12 (existing port) | 1857 MiB | ab548c3b...f8f0f0c |
| cp313 | 3.13.17 | 1649.9 MB | 22d63909f83c87598d057ddf814bd6122f6364cfa8bc513c6613a2672a464973 |
| cp314 | 3.14.11 | 1618.6 MB | e9daa85102c2cf7e8725b5c4240a96b77a95732336de06f1087488c291e865dd |

Each wheel is self-contained: Sage 10.10 (566 extension modules + 3 manual
LinBox modules), per-ABI Python dependencies, runtime DLLs, share data and
the full GAP 4.16.1 runtime with the optional package collection.

### Build fixes for the new ABIs
- `pid_t` conflict (conda `pthread_compat.h` __int64 vs CPython 3.13/3.14
  `pyconfig.h` int): `SAGE_PID_T_INT` switch in the conda header and the
  Givaro shims, plus `-Dc_args/-Dcpp_args=-DSAGE_PID_T_INT`.
- `-Db_ndebug=if-release` needed for vendored bliss asserts.
- build-time `sitecustomize.py` in the venvs adds the conda env DLL dirs
  (`os.add_dll_directory`) so `import cypari2` succeeds during configure;
  otherwise all cypari2-dependent modules are silently skipped.
- `pari/paricast.h` `coeff` macro conflicts with NTL: `#undef coeff` in
  `src/sage/libs/ntl/ntlwrap_impl.h`.
- cypari2 2.2.9 sdist MSVC patches and `pari_prefix`/`pari_datadir` config.

### Validation
Clean venvs (minimal PATH, no SAGE_*), `pip install --no-deps`:
import sage.all, factorization, polynomial, matrices, `sin(pi/3)`,
`SymmetricGroup(5).order()` 120, GF(2^8), sparse rational det/rank,
GAP 4.16.1 with GAPDoc/SmallGrp/guava, `pari('zeta(2)')`, numpy/scipy.
**All passed for cp313 and cp314.**

### Docs
- `docs/T94_MULTIPYTHON.md` / `.zh-CN.md` (full report),
- `docs/WHEEL_VERSIONS.md` / `.zh-CN.md` (availability updated),
- README wheel section updated; task board T100-T104 completed.
