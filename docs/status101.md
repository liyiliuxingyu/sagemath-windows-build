## 101. Import speed fix + T49 verification complete (goal round 2)

### Root cause of the 4-minute `import sage.all`
- The meson-python editable loader (`_sagemath_editable_loader.py`) in the
  skip-rebuild path (`MESONPY_EDITABLE_SKIP`) re-read and re-parsed
  `meson-info/intro-install_plan.json` and re-walked all installed sources on
  **every** Sage module import.  Cost: ~170 ms per module, ~250 s for
  `import sage.all`.
- Fix: cache the parsed tree with `@functools.lru_cache(maxsize=1)`
  (`_skip_rebuild_tree()`), patch kept in
  `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\patch_editable_loader.py` (re-apply after any
  editable-hook reinstall).  `import sage.all` now takes **~7 s**.
- This also explains and resolves: symbolic/special_functions
  `0xC0000409`/timeouts in check_final (they were 180 s timeouts during the
  250 s import), very slow doctest startup and PDF builds.

### check_final.py
- Rewritten earlier with per-case 180 s timeout, incremental output, result
  JSON and memory guard.  Additionally now uses **file redirection instead of
  PIPE** for child stdout/stderr: a descendant process inheriting the pipe
  kept it open and made the previous run hang forever; on timeout the whole
  process tree is killed with `taskkill /F /T`.
- Final run: **30/31 checks pass, total 118.6 s**.  Only failure:
  `interfaces_maxima` (the external `maxima` executable is not installed;
  `maxima_lib` works).
