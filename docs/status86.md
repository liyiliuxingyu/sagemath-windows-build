## 86. Sage GAP extension modules rebuilt against native libgap (2026-12-06)

### Done in this round (T02 progress)
- `src/meson.build`: the Windows `gap` dependency now links
  `D:/sn/winports/gap-msvc/libgap.lib` (was the old Cygwin import library);
  headers still come from `D:/sn/winports/gap/include/gap` (a copy of the
  patched native GAP 4.16.1 headers with config.h/version.h).
- `libgap-api.c`: `GAP_True/GAP_False/GAP_Fail` are now real initialized
  definitions and are pinned into `gap_native_exact.def`; they are exported
  by the DLL (previously link of the Sage extensions failed on them).
- Rebuilt the five GAP extension modules with `ninja -C build/cp312 -j1`
  (element, libgap, util, groups/libgap_wrapper, matrix/matrix_gap): all link
  OK against the native libgap.lib.
- Runtime DLL discovery: copied `libgap.dll`, `libgmp-10.dll`, `zlib.dll`
  next to every GAP-dependent extension module dir under build/cp312
  (libs/gap, groups, groups/matrix_gps, matrix, coding/codecan, combinat,
  combinat/root_system, geometry). Python does not search PATH for dependent
  DLLs, so this is required.
- `sage/libs/gap/util.pyx`:
  * `kernel_info()` on Windows returns (4.16.1, x86_64-pc-windows-native,
    <root>) directly (root from SAGE_GAP_ROOT or the installed native GAP
    root) instead of running `gap --systemfile` in a subprocess;
  * `initialize()` now skips `SaveWorkspace` on Windows (native build has no
    working saveload; the failed save aborted libgap initialisation).
- `sage/libs/gap/sage.gaprc`: autoloaded GAP packages are disabled on Windows
  (the official GAP packages contain Cygwin kernel modules and native GAP has
  no dynamic loading).
- Cygwin runtime: `D:/sn/winports/gap/runtime/bin/cygwin1.dll` was renamed to
  `cygwin1.dll.bak`. Some stale library (from the old Cygwin-based GAP work)
  loads cygwin1.dll during `import sage.libs.gap.*`, and the Cygwin runtime
  then crashes/loops (thousands of access violations). With cygwin1.dll
  unavailable, `import sage.all` succeeds again and the remaining Cygwin
  loads fail gracefully.
  TODO: identify and remove the stale Cygwin-linked module (it should be one
  of the remaining old GAP-dependent .pyd files: coding/codecan,
  combinat/enumeration_mod_permgroup, combinat/root_system/reflection_group*,
  geometry/palp_normal_form, groups/matrix_gps/group_element_gap - these still
  need a rebuild against the native libgap.lib).

### Current T02 state

    import sage.all                                    -> OK
    from sage.libs.gap.libgap import libgap            -> OK
    x = libgap(1 + 2)                                  -> OK (GAP computes 3)
    print(x)  -> GAPError: no method found for OutputTextString on 2 arguments

`libgap(1+2)` works end-to-end through the native GAP kernel. The only
remaining failure is when a GAP object is converted to a Python string:
`sage.libs.gap.element.capture_stdout()` calls
`OutputTextString(NEW_STRING(0), GAP_True)` through the C API; the same call
sequence works in a standalone ctypes test, so the next step is to determine
whether the temporary GAP string is garbage collected (GASMAN stack scanning
between GAP_EnterStack/GAP_LeaveStack in the Cython extension) or the method
selection state differs inside the Sage process.

### Test scripts (in D:/sn/singular-port)
- test_t02_gap_python.py/.bat (import + libgap eval)
- test_import_sageall_only.py/.bat, test_groups_import.py, test_matrixgps_import.py
- test_veh.py (vectored exception handler tracing)
- build_gap_pyd.bat (rebuild the 5 GAP extension modules)
- rebuild_util_pyd.bat, relink_libgap_booleans.bat
- smoke_native_libgap.py/.bat, smoke_capture.py/.bat
