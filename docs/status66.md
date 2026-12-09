## 66. T09 ConPTY backend (finished) + T05 ECL investigation (2026-12-06)

### T09 ConPTY - completed
- pywinpty installed with pip; src/sage/interfaces/sagespawn.py gained
  conpty_available() and WindowsConPTYSpawn (send/sendline/read/isalive/
  wait/close), backed by the Windows 10 1809+ pseudoconsole API.
- Demo: spawning cmd.exe, sending "echo hello-conpty", reading the pty output
  (ANSI/control sequences included) and getting exit status 0 works
  (test_conpty_spawn.log: CONPTY_SPAWN_OK).
- Scope note: SageSpawn keeps pexpect/PopenSpawn as default for compatibility;
  interfaces can opt in when conpty_available() is true.

### T05 Maxima / ECL - root cause of the fas failure
- A minimal experiment shows the conda ECL build cannot load ANY compiled
  fasl, even for a trivial "hello" file:
    compile-file -> hello2.fas; (load "hello2.fas") ->
    LOAD: Could not load file ... (Error: "The operation completed
    successfully.")
  So this is not Maxima-specific: ECL's bytecode fas loader is broken in the
  conda build (load fails with Windows error code 0).
- Consequence: building/loading Maxima fasls with this ECL is impossible;
  T05 needs either a different ECL build (from source, e.g. the MSVC build
  files shipped with ECL) or a different Lisp for the maxima executable
  (SBCL) - while maxima_lib embedding itself fundamentally needs a working
  ECL.
- Recorded on the task board; T05 stays in progress/blocked on the ECL
  runtime.

### Task board
- T09 complete -> 29 of 34 completed.
  Remaining: T02/T03 (GAP runtime), T05 (ECL), T28, T32.
