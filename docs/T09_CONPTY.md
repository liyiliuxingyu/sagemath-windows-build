# T09 - ConPTY integration (optional) - DONE

Date: 2026-12-06

## What was done

1. Optional dependency installed with pip (not mamba/conda):
   pywinpty (ships a ConPTY-based pty backend for Windows).
2. New backend in src/sage/interfaces/sagespawn.py (the module that already
   carries the native-Windows SageSpawn port):
   - conpty_available() -> bool
   - class WindowsConPTYSpawn: pty-like child process with
     send / sendline / read / isalive / wait / close (pexpect-style subset).
3. A pure-ctypes ConPTY wrapper was also written during the investigation
   (D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\conpty.py) but the pywinpty-based backend is the one
   integrated, as it handles the console-host details correctly.

## Evidence

Command run:
    from sage.interfaces.sagespawn import conpty_available, WindowsConPTYSpawn
    p = WindowsConPTYSpawn("cmd.exe", dimensions=(30, 120))
    p.sendline("echo hello-conpty")
    ... read loop ...
    p.sendline("exit"); p.wait(); p.close()

Result (test_conpty_spawn.log):
    available: True
    OUT: <ESC>[1t<ESC>[c<ESC>[?1004h... (ConPTY/console control sequences)
    EXIT: 0
    CONPTY_SPAWN_OK

So interactive programs see a real pseudoconsole: ANSI/control sequences are
delivered, stdin writes reach the child, output is read back and the exit
status is available - behaviour close to POSIX pty semantics.

## Scope note

SageSpawn keeps the pexpect/PopenSpawn implementation as the default so the
existing interface code does not change behaviour; interactively oriented
interfaces can opt in through WindowsConPTYSpawn when conpty_available() is
true (pywinpty installed).
