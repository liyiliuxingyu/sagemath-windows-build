## 44. Task-board execution: T23, T24 (2026-12-05)

### T23 sage CLI wrapper commands - DONE
- src/sage/cli/__init__.py was restructured:
  - all heavy command modules (eval/run-file/notebook/interactive shell) are
    imported lazily inside main(), so wrapper commands start quickly instead
    of triggering a full Sage import;
  - a new _dispatch_compat_command(args) handles the POSIX-sage-wrapper
    commands before argparse:
      -t/--test (serial doctests, as before), --docbuild/-docbuild,
      -sh/--sh (run a command or start COMSPEC with the Sage environment),
      -b/--build (runs D:\\sn\\singular-port\\run_fullbuild.bat),
      -pip/--pip, -i/--install (friendly "not supported" message, exit 1),
      --upgrade (same), --package (list is implemented, other subcommands not);
  - the --help output has an epilog listing all compatibility commands.
- Verified (test_t23b.bat / test_t23c.bat):
  sage --help lists the commands and exits 0; sage -pip --version works;
  sage --package list prints the packages of build/pkgs; sage -sh echo ...
  prints; sage -i and --upgrade print the notices and return 1;
  sage -b runs run_fullbuild.bat (FULLBUILD=0); sage --docbuild --help works.

### T24 sage --docbuild - DONE
- Implemented in the same cli module: _run_docbuild() resolves the port's
  build tree (<root>/build/cp312/src/doc), sets SAGE_DOC/SAGE_DOC_SRC,
  SAGE_NUM_THREADS=1 and SAGE_DOCBUILD_SKIP_SOURCES=1, appends <root>/src to
  sys.path, imports sage_docbuild.__main__ and calls its main() with
  sys.argv = ["sage-docbuild", ...].
- Bug found and fixed: sage_docbuild.main() returns None on success; the
  handler used to return that None, so main() fell through to argparse with
  the original --docbuild arguments ("error: unrecognized arguments:
  --docbuild", exit code 2) after a successful build. Now None is mapped to 0.
  The temporary SAGE_CLI_DEBUG instrumentation used to find this was removed.
- Verified: sage --docbuild -D lists all documents (exit 0);
  sage --docbuild en/faq html finishes with exit 0 and reports
  "no targets are out of date" / "Build finished";
  sage --docbuild --help shows the full docbuild help.
  Evidence: docs_build/test_t24f.log.

### Task board status
- Completed: T06, T07, T10, T22, T23, T24, T30, T31 (8 of 34).
- Remaining P1/P2: T11 (linbox/fflas/givaro decision for matrix variants),
  T20 (full PDF docs, machine hours), T16/T17 (doctest dispatcher/timeout),
  T29 (Jupyter), T01/T02/T03 (GAP), T04/T05 (Maxima/ECL), and the other
  optional packages.
