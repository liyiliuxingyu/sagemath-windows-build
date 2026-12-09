## 58. Task-board execution: T08 sagespawn fallback (2026-12-06)

### T08 sagespawn compatibility - DONE
- New pure-Python file src/sage/interfaces/sagespawn.py, installed only on
  Windows (sage/interfaces/meson.build gained a conditional
  py.install_sources).  Reason: sagespawn.pyx uses POSIX ptyprocess/fork/
  killpg and is skipped on Windows, so "from sage.interfaces.sagespawn import
  SageSpawn" used to fail.
- The fallback implements SageSpawn on top of pexpect's pipe-based
  PopenSpawn: accepts command string/list plus name, quit_string, echo,
  maxread, ignore_sighup, logfile, env, preexec_fn; provides expect,
  sendline, terminate, close, isalive, _keep_alive, setecho, and a
  SagePtyProcess stub; keeps a ContainerChildren context for parity.
- Degradation path is explicit: native Windows has no pseudo-terminal, so
  echo control and line-buffering semantics are not available; the Expect
  class in sage/interfaces/expect.py already uses its own WindowsSpawn pipe
  implementation for interactive interfaces.  ConPTY (T09) remains optional
  and unimplemented.
- Verification (test_t08.log): platform win32; SageSpawn imported; a child
  'python -c "print(42)"' spawned, expect("42") matched, repr printed
  "test-child with PID ... running ...", close() worked; exit code 0.

### T20
- The PDF driver was paused for the rebuild and restarted afterwards.

### Task board
- Completed: 25 of 34.  Remaining: T01/T02/T03 (GAP), T04/T05 (Maxima/ECL),
  T09, T18, T28, T32.
