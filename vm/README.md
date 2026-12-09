# VM / Cygwin-MSYS2 track (historical)

The first phase of the project investigated a VM/Cygwin-style approach and
studied the reference Sage-on-Windows builds (MSYS2/Cygwin). These attempts
were blocked: the official Windows GAP runtime is Cygwin/MSYS2-built and its
`libgap.dll` cannot be loaded reliably inside a native Python process, and a
full Cygwin/MSYS2 dependency chain conflicts with the native-Windows goal.

The final port therefore uses the native MSVC/clang-cl track in `../msvc/`,
which contains no Cygwin/MSYS2/WSL dependency (verified by a dependency scan
of all built extension modules).

## Contents

- `notes/` - historical documents from that phase:
  - `BLOCKED_REPORT.md` - why the MSYS2/Cygwin GAP runtime could not be used;
  - `HANDOVER.md` - handover notes from the earlier phase;
  - `FINAL_BLOCKED_ASSESSMENT.md` - final assessment of the blocked items.
- `scripts/` - Cygwin/MSYS2 dependency scanners and GAP-trace helpers
  (`scan_cygwin_deps.*`, `test_cygwin_trace*.*`).

## If a VM-based build is attempted again

1. Use a Linux VM (VirtualBox/Hyper-V/QEMU) with a normal native Linux
   SageMath build; that avoids all Windows toolchain issues.
2. If the goal is Windows + Cygwin/MSYS2, the hard blocker remains the GAP
   runtime ABI; the MSVC track replaced it with a rebuilt native
   `libgap.dll` (see `../msvc/`).
3. Keep the VM's build scripts separate from the native MSVC track to avoid
   mixing toolchains.