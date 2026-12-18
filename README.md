# SageMath 10.10 - Native Windows build (MSVC / clang-cl)

[ä¸­æè¯´æè§ä¸æ¹](#ä¸­æè¯´æ)

This repository contains the scripts, patches, configuration and bilingual
engineering reports for building **SageMath 10.10 natively on Windows 10/11
x64** with the MSVC toolchain (MSVC 19.29 / clang-cl, MSVC ABI), without
WSL, Cygwin, MSYS2 or MinGW in the final build.

**MinGW-w64 track (2026-12-16): SageMath 11.0.0.rc0 from-scratch MinGW-w64 build is complete** — single EXE installer, portable 7z, cp312/cp313/cp314/cp315 self-contained wheels, MinGW-native GAP 4.16.1 + full GAP package set, gfan, fpylll/pplpy/cvxopt, Maxima/PARI/Singular/FLINT. See [docs/MINGW64_SAGE_11.0rc0.md](docs/MINGW64_SAGE_11.0rc0.md) and release [mingw64-sage-11.0rc0-2026-12-16](https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/mingw64-sage-11.0rc0-2026-12-16).

**Round 426 update (2026-12-17): all Python versions are now MinGW CPython.** cp312 = MinGW CPython 3.12.12, cp313 = MinGW CPython 3.13.11, cp314 = MinGW CPython 3.14.11, cp315 = from-source MinGW CPython 3.15.3. New wheel tags are `cp312-cp312-mingw_x86_64_ucrt_gnu`, `cp313-cp313-mingw_x86_64_ucrt_gnu`, `cp315-cp315-mingw_x86_64_ucrt_gnu`; the old MSVC-CPython `*win_amd64.whl` assets were removed. Three self-contained MinGW CPython runtime zips (`mingw-python-3.12.12-ucrt64-runtime.zip`, `...3.13.11...`, `...3.15.3...`) plus updated `README-WHEELS.md`/`SHA256SUMS.txt` were added to the same release. **Round 427 update (2026-12-18): the MinGW cp312/cp313/cp315 wheels were rebuilt with the full optional dependency set (scipy 1.17.1, matplotlib 3.10.9, pillow 13.0.0, psutil, pyzmq, tornado, debugpy, contourpy, kiwisolver, markupsafe, fonttools, argon2-cffi-bindings; cp315 additionally fpylll/pplpy/primecountpy) plus a complete `sage/_runtime/bin` DLL set, re-verified from scratch (fresh MinGW CPython + pip + clean PATH + cmd), and re-uploaded with updated SHA-256 (see SHA256SUMS.txt in the release).**

**Round 428 (2026-12-18):** the release now keeps both wheel families — the MinGW wheels (`*-mingw_x86_64_ucrt_gnu`) and the MSVC-CPython wheels (`*-win_amd64`) for 11.0.rc0. The complete portable build kit (scripts + patches + step-by-step guide) is committed under [`mingw/toolkit/`](mingw/toolkit/) and [`docs/MINGW_BUILD_HOWTO.md`](docs/MINGW_BUILD_HOWTO.md), so the whole build can be reproduced on another Windows machine.

Status (2026-12-09, MSVC track): all porting tasks are complete (task board 94/94),
full CI PASS, and the remaining known limitations are documented in
`docs/LIMITATIONS.md`.

## Repository layout

| directory | contents |
|---|---|
| `msvc/` | the native MSVC/clang-cl build track: build/verification scripts, Sage source patches, winports (Givaro, GAP, FFLAS-FFPACK, LinBox) build assets |
| `vm/` | historical Note: the early project phase tried to use a Cygwin/MSYS2-style toolchain (and a VM) - the notes and Cygwin-scan scripts are kept here; the final MSVC track does not depend on them |
| `mingw/` | MinGW-w64 track: `11.0rc0/` scripts + full-optional SageMath 11.0.rc0 build/release (2026-12-16); older `README.md` context |
| `docs/` | bilingual (EN + zh-CN) project reports, status/handoff logs, limitations, usage notes, bilingual index |
| `tools/` | helper scripts (e.g. `make_sage_patches.py`) |

## MSVC build track (quick overview)

All paths below are those used on the development machine; adapt them to Your
own disk layout (the scripts are parameterised by environment variables where
practical).

1. **Host prerequisites**: Windows 10/11 x64, Visual Studio 2019 BuildTools
   (`cl`, `link`, `lib`), clang-cl (from the VS installation or conda),
   a conda environment `sage-dev` with the Sage dependencies (GMP, MPFR,
   FLINT, NTL, PARI/GP, Singular, ...), Python 3.12, meson-python.
2. **Givaro 4.2.0** (native library): `msvc/winports/givaro-msvc/` scripts
   build `givaro.lib` with clang-cl; used by `element_givaro` modules.
3. **GAP 4.16.1 runtime + native MSVC GAP kernel**: see
   `msvc/winports/` and the GAP scripts (`rebuild_gap_*.bat`,
   `gap_link_attempt3.bat`, ...). The official Windows GAP runtime is
   Cygwin/MSYS2-built; the native kernel (`libgap.dll`) is rebuilt with
   clang-cl and the official GAP library tree is used for the GAP language
   level.
4. **FFLAS-FFPACK 2.5.0 / LinBox 1.7.0** (native headers + small library):
   `msvc/scripts/fflas_linbox_msvc_setup.py` stages and patches the header
   trees; `msvc/scripts/build_linbox_native.bat` builds `liblinbox.lib` and
   the LinBox-dependent Sage modules (`matrix_modn_dense_float`,
   `matrix_modn_dense_double`, `matrix_rational_sparse`) with clang-cl, and
   `patch_install_plan_linbox.py` registers them in the editable install.
5. **Sage source tree**: apply
   `msvc/sage-patches/sagemath-10.10-native-windows.patch` to a pristine
   `sagemath-10.10/src` tree (or use the full modified files under
   `msvc/sage-patches/files/`). Configure/build with meson-python inside
   the `sage-dev` environment (see `msvc/scripts/env_sage_dev.bat` for the
   environment variables used in the project).
6. **Post-build**: install Singular gftables, register the manually built
   LinBox modules (see step 4), and run
   `msvc/scripts/run_verify.bat` and `run_ci.bat --with-check-final`.

Key reports:
- `docs/STATUS.md` - full chronological engineering log (sections 1-136).
- `docs/HANDOFF.md` - compact handoff notes.
- `docs/BILINGUAL_INDEX.md` - index of all bilingual reports.
- `docs/T92_FFLAS_LINBOX_MODULES.md` - native FFLAS/LinBox module build.
- `docs/T91_GAP_FIX.md` - GAP/libgap initialization crash fix.
- `docs/LIMITATIONS.md` - known limitations.

## Patches

`msvc/sage-patches/sagemath-10.10-native-windows.patch` is a unified diff
against the official SageMath 10.10 source tree. Apply with:

    git apply -p1 msvc/sage-patches/sagemath-10.10-native-windows.patch
    # or: patch -p1 < msvc/sage-patches/sagemath-10.10-native-windows.patch

`msvc/sage-patches/files/` additionally contains the complete modified
files, and `FILES.md` lists them.

## VM track

The early phase of the project investigated a VM/Cygwin-style build and
the reference Sage-on-Windows builds (MSYS2/Cygwin). Those attempts were
blocked by the Cygwin/MSYS2 ABI of the official GAP runtime and are
documented in `vm/notes/`; `vm/scripts/` contains the Cygwin dependency
scan helpers. The final build track is the native MSVC one.

## MinGW track (future work)

`mingw/` is a placeholder for a possible future from-scratch MinGW-w64
build. It contains a plan and notes on the differences from the MSVC
track; nothing there is built or tested yet.

## Full project backups (GitHub Releases)

The complete development trees are archived as split 7-Zip volumes in the
GitHub release **backups-2026-12-09**:
https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/backups-2026-12-09

| archive | contents |
|---|---|
| `singular-port.7z.001` | all port scripts, logs and task artefacts (~22 GiB raw) |
| `sage-10.10.7z.001` | Sage 10.10 sources + built tree (~5 GiB raw) |
| `winports.7z.*` | native dependency/build trees (GAP, Givaro, FFLAS/LinBox, TeX, caches) |
| `conda-env-sage-dev.7z.*` | the `sage-dev` conda environment (binary environment) |

Extract with:

    7z x <archive>.7z.001 -o<target-dir>

Checksums, sizes and file lists are in `docs/BACKUPS_MANIFEST.md`. The
repository itself (scripts, patches, reports) is the primary deliverable;
the archives are a complete snapshot including build outputs and caches.

## Installable wheels (pip)

Self-contained wheels for CPython 3.12, 3.13 and 3.14 on Windows x64 are
published in the GitHub release **wheel-multiabi-2026-12-10**:
https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/wheel-multiabi-2026-12-10

    py -3.13 -m venv C:\SageEnv
    C:\SageEnv\Scripts\pip install sagemath-10.10-cp313-cp313-win_amd64.whl
    C:\SageEnv\Scripts\sage -c "print(factor(2024))"

Assets: `sagemath-10.10-cp312-cp312-win_amd64.whl` (1857 MiB),
`...cp313-cp313...` (1649.9 MB), `...cp314-cp314...` (1618.6 MB). Each wheel
bundles Sage 10.10, the Python dependencies for its ABI, runtime DLLs, share
data and the full GAP 4.16.1 runtime including the optional package collection.
Full variants (Cremona database + all bundled packages) are split 7z archives
`sagemath-10.10-cp312-full.7z.001/.002`, `...cp313-full...`, `...cp314-full...`
in the same release; extract with 7-Zip and pip-install the contained wheel.
Builder/test scripts: `tools/wheel/`; details: `docs/T93_WHEEL.md` and
`docs/T94_MULTIPYTHON.md`; Python 3.7-3.15 status: `docs/WHEEL_VERSIONS.md`.

## MinGW-w64 portable SageMath (passagemath 10.8.15)

A runnable MinGW-w64 (UCRT64) build of SageMath is published in the
release **mingw64-sage-2026-12-11**:
https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/mingw64-sage-2026-12-11

It is the modular passagemath 10.8.15 distribution built with gcc 16.2.0
and Python 3.14.10 via MSYS2. Extract
`sagemath-mingw64-passagemath10.8.15.7z.001` with 7-Zip and run
`SageMath-MinGW64-10.8.15\sage.cmd --version` /
`...\sage.cmd -c "print(factor(2024))"`. The bundle is relocatable
(verified after moving and after extraction). Details and limitations:
`docs/MINGW64_SAGE.md`.
## License

MIT (see `LICENSE`). Third-party components (SageMath, GAP, Singular,
Givaro, FFLAS-FFPACK, LinBox, ...) keep their own licenses; this
repository only contains build scripts, patches and reports.

---

# ä¸­æè¯´æ

æ¬ä»åºåå«å¨ **Windows 10/11 x64 ä¸åçæå»º SageMath 10.10**ï¼MSVC 19.29 /
clang-clï¼MSVC ABIï¼æç»æå»ºä¸ä¾èµ WSL/Cygwin/MSYS2/MinGWï¼æéçèæ¬ãè¡¥ä¸ã
éç½®ååè¯­ææ¡£ã

ç¶æï¼2026-12-09ï¼ï¼ææç§»æ¤ä»»å¡å®æï¼ä»»å¡æ¿ 94/94ï¼ï¼å®æ´ CI PASSï¼å©ä½å·²ç¥
éå¶è§ `docs/LIMITATIONS.md`ã

## ç®å½ç»æ

| ç®å½ | åå®¹ |
|---|---|
| `msvc/` | åç MSVC/clang-cl æå»ºçº¿ï¼æå»º/éªè¯èæ¬ãSage æºç è¡¥ä¸ãwinportsï¼GivaroãGAPãFFLAS-FFPACKãLinBoxï¼æå»ºèµæ |
| `vm/` | æ©æå°è¯è¿ç Cygwin/MSYS2/èææºè·¯çº¿çåå²ææ¡£ä¸ Cygwin æ«æèæ¬ï¼æç»æå»ºçº¿ä¸ä¾èµå®ä»¬ |
| `mingw/` | æªæ¥ MinGW-w64 ä»é¶æå»ºçè®¡åå ä½ |
| `docs/` | åè¯­ï¼EN + zh-CNï¼å·¥ç¨æ¥åãç¶æ/äº¤æ¥æ¥å¿ãéå¶è¯´æãç¨æ³è¯´æãåè¯­ç´¢å¼ |
| `tools/` | è¾å©èæ¬ï¼å¦çæ Sage è¡¥ä¸ç `make_sage_patches.py`ï¼ |

## MSVC æå»ºçº¿ï¼æ¦è¦ï¼

1. **ä¸»æºä¾èµ**ï¼Windows 10/11 x64ãVS2019 BuildToolsãclang-clãconda ç¯å¢
   `sage-dev`ï¼GMP/MPFR/FLINT/NTL/PARI/Singular ç­ï¼ãPython 3.12ãmeson-pythonã
2. **Givaro 4.2.0**ï¼`msvc/winports/givaro-msvc/` ç¨ clang-cl æå»º `givaro.lib`ã
3. **GAP 4.16.1**ï¼å®æ¹ Windows GAP runtime + ç¨ clang-cl éå»ºçåç
   `libgap.dll`ï¼èæ¬è§ `msvc/winports/` ä¸æ ¹çº§ `rebuild_gap_*.bat`ã
   `gap_link_attempt3.bat` ç­ï¼ã
4. **FFLAS-FFPACK 2.5.0 / LinBox 1.7.0**ï¼`fflas_linbox_msvc_setup.py` çæå¹¶
   æè¡¥ä¸å¤´æä»¶æ ï¼`build_linbox_native.bat` æå»º `liblinbox.lib` åä¾èµ LinBox
   çä¸ä¸ª Sage æ¨¡åï¼float/double æ¨¡ç©éµãç¨çæçç©éµï¼ï¼
   `patch_install_plan_linbox.py` æ³¨åå° editable installã
5. **Sage æºç æ **ï¼æ `msvc/sage-patches/sagemath-10.10-native-windows.patch`
   åºç¨å°å¹²åç `sagemath-10.10/src`ï¼æç´æ¥ä½¿ç¨ `files/` ä¸çå®æ´ä¿®æ¹æä»¶ï¼ï¼
   å¨ `sage-dev` ç¯å¢ä¸­ç¨ meson-python æå»ºã
6. **æå»ºå**ï¼å®è£ Singular gftablesãæ³¨åæå·¥æå»ºç LinBox æ¨¡åï¼è¿è¡
   `msvc/scripts/run_verify.bat` ä¸ `run_ci.bat --with-check-final`ã

å³é®ææ¡£ï¼`docs/STATUS.md`ï¼å®æ´å·¥ç¨æ¥å¿ï¼ã`docs/HANDOFF.md`ã
`docs/BILINGUAL_INDEX.md`ï¼åè¯­æ¥åç´¢å¼ï¼ã`docs/T92_FFLAS_LINBOX_MODULES.md`ã
`docs/T91_GAP_FIX.md`ã`docs/LIMITATIONS.md`ã

## è¡¥ä¸

`msvc/sage-patches/sagemath-10.10-native-windows.patch` æ¯ç¸å¯¹å®æ¹ SageMath
10.10 æºç æ çç»ä¸ diffï¼`files/` å¦å«å®æ´ä¿®æ¹æä»¶ï¼`FILES.md` ååºæ¸åã

    git apply -p1 msvc/sage-patches/sagemath-10.10-native-windows.patch

## èææºè·¯çº¿

æ©æç ç©¶è¿èææº/Cygwin é£æ ¼æå»ºï¼ç±äºå®æ¹ GAP runtime ç Cygwin/MSYS2 ABI
éå¶èç»æ­¢ï¼ç¸å³åå²ææ¡£å¨ `vm/notes/`ï¼Cygwin ä¾èµæ«æèæ¬å¨
`vm/scripts/`ãæç»æå»ºçº¿ä¸ºåç MSVCã

## MinGW è·¯çº¿ï¼å°æªå¼å§ï¼

`mingw/` æ¯æªæ¥ MinGW-w64 ä»é¶æå»ºçè®¡åå ä½ï¼åå«ä¸ MSVC è·¯çº¿çå·®å¼è¯´æï¼
ç®åæ²¡æç»è¿æå»ºæéªè¯ã

## å®æ´å·¥ç¨å¤ä»½ï¼GitHub Releasesï¼

å®æ´å¼åç®å½ä»¥åå· 7-Zip å½¢å¼å½æ¡£å¨ GitHub Release **backups-2026-12-09**ï¼
https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/backups-2026-12-09

| å½æ¡£ | åå®¹ |
|---|---|
| `singular-port.7z.001` | å¨é¨ç§»æ¤èæ¬ãæ¥å¿ä¸ä»»å¡äº§ç©ï¼åå§çº¦ 22 GiBï¼ |
| `sage-10.10.7z.001` | Sage 10.10 æºç  + æå»ºæ ï¼åå§çº¦ 5 GiBï¼ |
| `winports.7z.*` | åçä¾èµ/æå»ºç®å½ï¼GAPãGivaroãFFLAS/LinBoxãTeXãç¼å­ï¼ |
| `conda-env-sage-dev.7z.*` | `sage-dev` conda äºè¿å¶ç¯å¢ |

è§£åå½ä»¤ï¼`7z x <archive>.7z.001 -o<ç®æ ç®å½>`ï¼æ ¡éªåãå¤§å°ä¸æä»¶æ¸åè§
`docs/BACKUPS_MANIFEST.md`ãä»åºæ¬èº«çèæ¬/è¡¥ä¸/æ¥åæ¯ä¸»è¦äº¤ä»ç©ï¼
å½æ¡£æ¯åå«æå»ºäº§ç©ä¸ç¼å­çå®æ´å¿«ç§ã

## å¯å®è£ wheelï¼pipï¼

é¢å CPython 3.12 / 3.13 / 3.14 çèªåå« Windows x64 wheel åå¸å¨ GitHub
Release **wheel-multiabi-2026-12-10**ï¼
https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/wheel-multiabi-2026-12-10

    py -3.13 -m venv C:\SageEnv
    C:\SageEnv\Scripts\pip install sagemath-10.10-cp313-cp313-win_amd64.whl
    C:\SageEnv\Scripts\sage -c "print(factor(2024))"

èµäº§ï¼`sagemath-10.10-cp312-cp312-win_amd64.whl`ï¼1857 MiBï¼ã
`...cp313-cp313...`ï¼1649.9 MBï¼ã`...cp314-cp314...`ï¼1618.6 MBï¼ã
æ¯ä¸ª wheel åç½® Sage 10.10ãå¯¹åº ABI ç Python ä¾èµãè¿è¡æ¶ DLLãshare
æ°æ®ä»¥åå®æ´ GAP 4.16.1 è¿è¡æ¶ï¼å«å¯éåéåï¼ãå®æ´çï¼å« Cremona æ°æ®åº
ä¸å¨é¨åç½®åï¼ä»¥åå· 7z åå¸ï¼`sagemath-10.10-cp312-full.7z.001/.002`ã
`...cp313-full...`ã`...cp314-full...`ï¼ç¨ 7-Zip è§£åå pip å®è£å¶ä¸­ç .whlã
æå»º/æµè¯èæ¬è§ `tools/wheel/`ï¼è¯´æè§ `docs/T93_WHEEL.md`ã
`docs/T94_MULTIPYTHON.md`ï¼Python 3.7-3.15 ç¶æè§ `docs/WHEEL_VERSIONS.zh-CN.md`ã

## MinGW-w64 ä¾¿æºç SageMathï¼passagemath 10.8.15ï¼

å¯è¿è¡ç MinGW-w64ï¼UCRT64ï¼ç SageMath åå¸å¨ Release
**mingw64-sage-2026-12-11**ï¼
https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/mingw64-sage-2026-12-11

å®æ¯ MSYS2 ä¸­ç¨ gcc 16.2.0 + Python 3.14.10 æå»ºç passagemath 10.8.15
æ¨¡åååè¡çãç¨ 7-Zip è§£å `sagemath-mingw64-passagemath10.8.15.7z.001`ï¼
è¿è¡ `SageMath-MinGW64-10.8.15\sage.cmd --version` /
`...\sage.cmd -c "print(factor(2024))"`ãè¯¥åå·²éªè¯å¯æ¢è·¯å¾ä½¿ç¨ï¼ç§»å¨å
åè§£åååå¯è¿è¡ï¼ãè¯¦æä¸éå¶è§ `docs/MINGW64_SAGE.md`ã
## è®¸å¯è¯

MITï¼è§ `LICENSE`ï¼ï¼SageMathãGAPãSingularãGivaroãFFLAS-FFPACKãLinBox
ç­ç¬¬ä¸æ¹ç»ä»¶ä¿çåèªè®¸å¯è¯ãæ¬ä»åºåªåå«æå»ºèæ¬ãè¡¥ä¸ä¸æ¥åã
