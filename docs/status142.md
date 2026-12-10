## 142. T94 full variants completed: Cremona + all packages (split 7z)

Full wheels (slim + Cremona database + cmake/imageio_ffmpeg/PySide6/
database_knotinfo) exceed the 2 GB per-asset limit, so they are published as
split 7-Zip archives in release **wheel-multiabi-2026-12-10**:

| archive | Python | parts |
|---|---|---|
| `sagemath-10.10-cp312-full.7z.001/.002` | 3.12 | 1500.0 + 763.9 MiB |
| `sagemath-10.10-cp313-full.7z.001/.002` | 3.13.17 | 1500 + 440 MiB |
| `sagemath-10.10-cp314-full.7z.001/.002` | 3.14.11 | 1500 + 411 MiB |

Full wheel sizes/hashes: cp312 2264 MiB; cp313 1940.4 MB
(sha256 1ed13dbc...), cp314 1910.9 MB (sha256 219796ee...).
Part hashes and extraction/installation instructions are in
`docs/T94_MULTIPYTHON.md`.

### Validation
cp313 and cp314 full wheels installed in fresh venvs (minimal PATH, no
SAGE_*): functional test passed (Sage import, factorization, polynomial,
matrix, `SymmetricGroup(5)`=120, GAP 4.16.1 with GAPDoc/SmallGrp/guava,
PARI, numpy/scipy) **and** Cremona database check
`CremonaDatabase().curves(11)` returned 1 curve (`CREMONA_RC=0`).

### Release assets (verified)
cp312/cp313/cp314 slim wheels + cp312/cp313/cp314 full split archives
(9 assets total). Release notes updated.
