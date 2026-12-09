
### T35 progress (round 65, end)
- After the GAP memory fix, `sage -t --serial
  src/sage/groups/perm_gps/permgroup_element.pyx` passes completely.
- `sage -t --serial src/sage/libs/gap/libgap.pyx util.pyx element.pyx`
  with feature detection enabled -> **All tests passed!**
  (Givaro conversion example re-tagged `# needs sage.libs.linbox`, since the
  expected NotImplementedError is a Givaro-specific behaviour).
- `sage -t --serial src/sage/interfaces/gap.py` still has 9 failures.  They
  are not GAP-core failures: the module docstring converts a GAP polynomial
  through the **Singular** interface and the produced Singular ideal differs
  from upstream (e.g. 8 terms vs 3 terms), so the later conversion/format
  examples cascade.  Next: triage the Singular conversion (variable order /
  pexpect protocol on Windows) as part of T35.
