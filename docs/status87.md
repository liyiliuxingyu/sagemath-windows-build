## 87. T02/T03 GAP integration works from Sage (2026-12-06)

### Root cause finally found: MSVC data-symbol imports from libgap.dll
Sage extension modules were compiled with `cl` against the GAP headers and
linked against `libgap.lib`.  For **data** symbols (GAP_True/GAP_False/GAP_Fail,
ElmListFuncs[], IsListFuncs[], LenListFuncs[], AssListFuncs[], InfoBags,
ObjsChar, ...) the declarations were plain `extern`, so MSVC resolved them
through a local thunk; the code then read garbage instead of the imported
variable.  Symptoms were: GAP method lookup failing for OutputTextString
(GAP_True read as garbage), list indexing crashing at ELM_LIST
(ElmListFuncs garbage), strong_generating_system crashing in
permgroup_element.pyd, etc.

Fix (in the native GAP headers, not in Sage):
- `common.h`: new macro
      #if defined(GAP_USE_DLL_IMPORTS) && defined(_MSC_VER)
      #define GAP_DATA_EXTERN __declspec(dllimport)
      #else
      #define GAP_DATA_EXTERN
      #endif
- 49 data declarations in lists.h, objects.h, records.h, stringobj.h,
  stats.h, calls.h, permutat.h, gasman.h now use `extern GAP_DATA_EXTERN`.
  (libgap-api.h already has its own dllimport handling for the booleans.)
- `src/meson.build` gap dependency adds `-DGAP_USE_DLL_IMPORTS` (Sage modules
  only); the GAP DLL build does not define it, so the DLL still defines the
  variables normally.
- All GAP headers copied to D:/sn/winports/gap/include/gap (include tree
  used by the Sage build).

### Rebuilt against the native libgap
All 14 libgap-linked extension modules were rebuilt successfully
(`ninja -C build/cp312 -j2 <targets>`, BUILD_RC=0):
  sage/libs/gap/{element,libgap,util}
  sage/groups/libgap_wrapper, sage/groups/perm_gps/permgroup_element
  sage/groups/perm_gps/partn_ref2/refinement_generic
  sage/groups/matrix_gps/group_element_gap
  sage/matrix/matrix_gap, sage/coding/codecan/{autgroup_can_label,codecan}
  sage/combinat/enumeration_mod_permgroup
  sage/combinat/root_system/{reflection_group_c,reflection_group_element}
  sage/geometry/palp_normal_form
The runtime DLLs libgap.dll/libgmp-10.dll/zlib.dll are copied next to each
of these modules (Python does not search PATH for dependent DLLs).

### Verified working (clean native GAP build, no debug instrumentation)
- `sage -c` (full Sage CLI, env GAP_PREFIX/PATH as below):
      import sage.all; SymmetricGroup(4).order()      -> 24
      list(SymmetricGroup(4))                        -> [(), (1,3)(2,4), ...]
      libgap.eval('Size(SymmetricGroup(5))')         -> 120
- T02/T03 functional script: libgap(1+2)=3, 2^10=1024, Factorial(10),
  lists, GF(5), SymmetricGroup(4), Size=24, IsPermGroup=true, String;
  Sage PermutationGroup order/element/power/is_abelian, S4 order 24.
- `SymmetricGroup(3).strong_generating_system(implementation='gap')` returns
  [[()], [(), (2,3)], [(), (1,3,2), (1,2,3)]] and iterating the group works.
- `sage.groups.all` imports; sage.all exports SymmetricGroup,
  PermutationGroup, PermutationGroupElement, GL, libgap (`_failed_modules`=0).

### Settings required at runtime
- PATH must contain D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc (libgap.dll) and the conda
  Library\bin (libgmp-10.dll/zlib.dll); GAP_PREFIX=D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc
  can be set so sage/libs/gap/__init__.py adds the DLL directory.
- D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\bin\cygwin1.dll renamed to cygwin1.dll.bak.
  Some old Cygwin-linked module still tried to load it during
  `import sage.libs.gap.*`; the Cygwin runtime then crashed with a flood of
  access violations.  Now all GAP-linked modules are native, so it is no
  longer needed.
- Sage sources patched for the native GAP: util.pyx kernel_info()
  Windows branch, skip SaveWorkspace on Windows, sage.gaprc autoload
  disabled.

### Remaining issue (next round)
`sage -t <file>` (doctest harness) crashes in its subprocess with an access
violation right after GAP initialisation, while `sage -c` and plain python
scripts work.  The doctest subprocess imports the full sage.doctest stack
(cysignals SIGSEGV handlers etc.) before the crash, so this is likely an
interaction between the GAP signal/stack setup and the doctest harness.
T02 acceptance (modules import and work) is met; T03 acceptance
(doctest run) still needs this fixed.

Also noted: native gap.exe exits with 0xC0000005 at QUIT (shutdown path)
- harmless for libgap usage but worth fixing later; GAP prints a syntax
warning for streams.gi UNIXSelect because HAVE_SELECT is not defined.
