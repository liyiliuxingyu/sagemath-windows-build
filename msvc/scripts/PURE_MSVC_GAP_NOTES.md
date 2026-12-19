# 纯 MSVC GAP 4.16.1 重建记录（2026-12-20）

## 目标
用 MSVC 重建 SageMSVC 10.10 wheel 的 GAP 4.16.1，使 cp315 wheel 不再依赖 MinGW GAP（纯 MSVC）。

## 主要步骤 / 修复
1. 安装 VS 2022 BuildTools（cl 19.44）+ MSYS2 clang-cl 23.1.8。
2. `msvc/build-kit/runtime/gap-msvc/src` 的 GAP 源码用 `cl /O2 /MD /EHsc /FI gap_msvc_compat.h` 全量重编（83 文件）。
   - `common.h`: TRUE/FALSE 宏与 Windows 头冲突 → #undef 再 enum。
   - `include/gap_msvc_compat.h`: 修 `__builtin_clz/clzl/clzll` 宏（原为 `width*8-1-_lzcnt_*` 是 bit-length-1，GCC 语义是前导零数 → 改成 `_lzcnt_u32/u64`）。
     这个 bug 让 `LogInt(2,2)` 返回 62（应为 1）→ GF(2) 的 d=62 → 无限递归 `GF->LargeGaloisField->ZNC->ConwayPolynomial->GF`。
   - 加 SIGCHLD=17，__builtin_popcountll→__popcnt64，intrin.h。
   - `intfuncs.c`: VLA → _alloca；`c_oper1.c`: 零参 NewPlistFromArgs() → NewEmptyPlist()（避免 cl 0/0 崩溃）；
     `syntaxtree.c`: Compilers[] 前向声明 → Compilers[193]（cl 仍 ICE，改用 clang-cl 编该文件）；`sysfiles.c` 加 compat include；
     `iostream.c` 加 SIGKILL/SIGCHLD 定义。
   - `lib/files.gd`: `DirectoriesSystemPrograms` 的 `if IsBound(path)` 在 PATH 未绑定时 path=fail → `if path <> fail then`。
   - `gap.ini`: 加 `SetUserPreference("SaveAndRestoreHistory", false);`（否则 ReadCommandLineHistory → StringFile("~/.gap_hist") 卡死）。
3. 链接: link @objs.rsp (82 obj，排除 compstat_empty.obj) + libgmp.dll.a + libzlib1.dll.a + /STACK:268435456 → gap.exe (1,779,712 B)；
   link /DLL /DEF:gap_native.def → libgap_new.dll (1,844,224 B)。
4. wheel v2: 在 `_puremsvc` 的 cp315 wheel 基础上替换 sage/runtime/gap-msvc/gap.exe（+zlib1.dll），更新 gap.ini / files.gd / RECORD；
   文件名 `sagemath-10.10-1-cp315-cp315-win_amd64.whl`（build tag 1），sha256 524d8518417b976b56e2d13197ec2d6514a25d5da766d89990be2227595a999a，1,393,432,064 B。

## 验证
- 全新 CPython 3.15.3 venv：`pip install --no-deps` v2 wheel → `from sage.all import *`: SymmetricGroup(4).order()=24, factor(123456)=2^6*3*643。
- `python -m sage.cli`：banner + sage: 提示符，GAPORDER 24，正常退出。

## 产物
- GitHub release wheel-msvc-numpy255-2026-12-13: asset `sagemath-10.10-1-cp315-cp315-win_amd64.whl`。
- 本地: `_puremsvc/v2/sagemath-10.10-1-cp315-cp315-win_amd64.whl`; `_gaprebuild/test_gap.exe`, `libgap_new.dll`。
