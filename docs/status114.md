## 114. T72 diagnosis: LLP64 unsigned-long overflow in GF(p^2) construction

### Evidence
- `GF((2^16+1)^2)` works; `GF((2^61-1)^2, implementation='pari_ffelt')` and
  `GF((2^63-25)^2, ...)` fail with **OverflowError: Python int too large to
  convert to C unsigned long**; `GF((2^64+13)^2)` and
  `GF((2^128+51)^2)` crash with **0xC0000005 access violation**
  (the latter also reproduces via `GF(p)` -> Conway/algebraic-closure path).
- `GF(2^64+13)` (prime field) itself works, so the problem is in the
  extension-field (FFELT) construction path with a large characteristic.
- Root-cause hypothesis: this is an **LLP64** issue - on native Windows
  `unsigned long` is 32 bits (not 64 as on Linux).  Places in Sage/PARI
  bindings that convert the characteristic or PARI `ulong` values to
  `unsigned long` overflow above 2^32 and can corrupt memory for larger
  characteristics, producing the observed OverflowError/AV split.

### Next steps for T72
- Audit `cdef ... unsigned long` / `ulong` conversions in
  `sage/rings/finite_rings/element_pari_ffelt.pyx`,
  `sage/libs/pari/*.pxd`, and PARI-FFELT constructors; use 64-bit types
  (`uint64_t`/`unsigned long long`) or GEN-based calls.
- Add a regression test with p around 2^32, 2^61, 2^64, 2^128.

### Other T71/T72 progress (same round)
- gftables root cause fix and m4rie GF(2^e) matrix fallback (see section 113)
  are in place; retests show place.py and echelon_matrix.pyx passing.
- Remaining 0xC0000409 files (bernoulli_mod_p, fraction_field_element,
  function_field) are being triaged; space_of_holomorphic_differentials on
  GF(5)[y] extension appears to be one hot spot (hangs/crashes).
