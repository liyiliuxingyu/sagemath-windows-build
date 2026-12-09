## 139. T93 update: full GAP runtime included; release assets

### Wheel variants (release wheel-2026-12-09)
- `sagemath-10.10-cp312-cp312-win_amd64.whl` (1.86 GB): single-file,
  pip-installable, **complete GAP 4.16.1 runtime incl. optional package
  collection** (`sage/runtime/gap/pkg`, 54618 entries); omits Cremona
  database and build-only packages (cmake/imageio_ffmpeg/PySide6/
  database_knotinfo) to stay below the 2 GB GitHub asset limit.
- `sagemath-10.10-fullgap.7z.001/002`: complete wheel (2264 MiB) including
  Cremona database; extract and `pip install`.

### Validation
- Full wheel installed into a clean venv; functional test passed (Sage,
  factorization, polynomial, GF(7) matrix, SymmetricGroup(5), GF(2^8),
  sparse rational det/rank, integral).
- GAP packages: GAPDoc/SmallGrp/guava load (`true`); atlasrep/hap/io fail
  on Cygwin-compiled kernel modules (pre-existing native-Windows limit).
- pip prints `RECORD line has more than three elements` warnings for GAP
  filenames containing commas; installation completes, cosmetic only.

### Python versions
- Only CPython 3.12 is built/supported: SageMath 10.10 requires
  `>=3.12, <3.15`; cp312 extension ABI cannot be relabelled. Building
  cp313/cp314 requires rebuilding all extensions and binary deps on
  Windows (multi-week); 3.7-3.11 unsupported upstream, 3.15 excluded.
  Details: `docs/WHEEL_VERSIONS.md` / `.zh-CN.md`.
