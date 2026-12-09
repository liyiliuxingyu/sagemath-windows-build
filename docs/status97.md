## 97. T36 complete: Windows GAP Process/Exec + doctest fd capture (goal round 3)

### Windows ExecuteProcess for native GAP
`src/iostream.c` (the `GAP_DISABLE_SUBPROCESS_CODE` branch) now implements
`FuncExecuteProcess` with `CreateProcessA`:
- strings are quoted only when necessary (cmd.exe misparses a quoted `/C`)
- the program path and working directory are converted to backslashes
  (cmd.exe misparses forward slashes in the executable path)
- GAP stream file descriptors are mapped to OS handles via
  `SyBufFileno` + `_get_osfhandle`; -1 becomes the NUL device;
  `FreezeStdin` is set while waiting; the exit code is returned.
`iostream.c` was recompiled and `libgap.dll`/`gap.exe` relinked.

### GAP-side PATH handling
The kernel splits `PATH` at ':' (POSIX), which mangles Windows paths.
`lib/files.gd` `DirectoriesSystemPrograms()` now re-splits PATH at ';' on
Windows (accepting both `PATH` and `path` env keys).
`PathSystemProgram("cmd.exe")` -> `C:\Windows\system32/cmd.exe`.

### Doctest capture of child-process output
`sage/doctest/forker.py` `SageSpoofInOut` on Windows now redirects file
descriptors 1/2 to a temporary file with `os.dup2` (in addition to the
Python-level StringIO capture) and merges the fd output in `getvalue()`.
This makes `os.system()`/GAP `Exec()` output visible to doctests like on
POSIX.  `libgap.pyx` now initializes GAP eagerly at import time so that
kernel startup diagnostics do not land in the first doctest example.

### Verification
    libgap.eval('Exec("echo hello from the shell")')  -> prints hello
    GAP Process(...) with OutputTextFile               -> exit code 0, file 'hello'
    sage -t --serial src/sage/libs/gap/element.pyx     -> All tests passed (528)
    sage -t --serial src/sage/libs/gap/util.pyx libgap.pyx -> All tests passed
    sage -t --serial src/sage/misc/functional.py       -> All tests passed
    sage -t --serial src/sage/misc/sage_timeit.py      -> All tests passed
`element.pyx` Exec doctest is un-tagged again (upstream expectation).

### T44 documentation PDFs (in progress, blocked)
Full PDF batch for all 115 manuals failed: LuaLaTeX aborts with
'polyglossia: Language english not found in language.dat.lua'.
`initexmf --mklangs` was run (rc 0) to regenerate the language database;
a single-manual retest then failed earlier in the pipeline because the
documentation-source generation subprocess (`sage.cli --help`) crashed with
0xC0000409; the workaround is to set SAGE_DOCBUILD_SKIP_SOURCES=1 (sources
are already generated) and retry the PDF build next round.
