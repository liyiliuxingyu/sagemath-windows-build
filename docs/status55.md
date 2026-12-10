## 55. Task-board execution: T25 sage -i implementation (2026-12-06)

- sage/cli/__init__.py now has a real sage -i/--install handler
  (_run_install), replacing the previous "not implemented" stub:
  - pure-data packages (database_knotinfo, database_matroids) are installed
    with pip if necessary and registered in
    D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\installed_spkgs.json (JSON with installed_at and
    method fields);
  - compiled or unknown package names produce a friendly error that points
    to the MSVC / conda_fetch.py workflow instead of trying to build;
  - no arguments prints a short usage text.
- Help text: "sage --help" now lists
  -i, --install PKG   install/register pure-data packages (see port notes).
- Verification (test_t25.log):
  - sage -i database_knotinfo -> "installed/registered", exit 0, registry
    JSON written with database_knotinfo entry;
  - sage -i gap -> friendly "not supported by the native-Windows port"
    message, exit 1;
  - sage -i no_such_pkg_xyz -> same friendly message, exit 1;
  - sage --help shows the updated -i line.
- Limitations: only pure-data packages are supported automatically; compiled
  spkgs still require the manual MSVC port recipe (HANDOFF.md).
- Task board: completed 21 of 34 (T06, T07, T10, T11, T12a-d, T16, T17,
  T20, T21, T22, T23, T24, T25, T26, T27, T29, T30, T31).
