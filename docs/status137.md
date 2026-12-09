## 137. Full project backup published as GitHub Release backups-2026-12-09

### Release
- https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/backups-2026-12-09

### Archives (split 7-Zip volumes, -v1700m)
| archive | volumes | compressed size | contents |
|---|---|---|---|
| singular-port.7z.001 | 1 | 169.0 MiB | port scripts, logs and task artefacts (22 GiB raw) |
| sage-10.10.7z.001 | 1 | 428.5 MiB | Sage 10.10 sources + built tree (5 GiB raw) |
| winports-lite.7z.001-004 | 4 | 5486.4 MiB | native dependency trees (GAP, Givaro, FFLAS/LinBox, TeX, maxima, ...) |
| conda-env-sage-dev.7z.001-002 | 2 | 2253.9 MiB | sage-dev conda environment (binary) |
| winports-caches.7z.001-020 | 20 | 32770.2 MiB | winports pkgs/ + sage-data/ download caches |
- Total: 28 volumes, ~40.1 GiB compressed.

### Documentation
- `docs/BACKUPS_MANIFEST.md`: per-volume sizes and SHA-256 checksums,
  extraction instructions and notes.
- README: full-backup section (EN + zh-CN).
- Notes: 7 unreadable junctions under `sage-10.10/pkgs/sagemath-*` skipped;
  5 Windows-invalid filenames in winports caches skipped by 7-Zip (warnings
  only); extraction with `7z x <name>.7z.001 -o<target-dir>`.

### Verification
- Uploaded assets checked via `gh release view` (asset count and names).
- Checksums generated from the local archives after compression.
