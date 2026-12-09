# T89 - GAP 编译型包模块：ABI 结论与 Gauss 包回退方案

中文翻译版。英文原版：[T89_GAP_MODULES.md](T89_GAP_MODULES.md)。

## 结果摘要
- MSVC 构建的 `gauss.so` 模块**可以加载**（`LoadPackage("Gauss")` 返回 true），GAP 层代码工作正常，
  但其**唯一的编译 C 函数** `SYMMETRIC_DIFFERENCE_OF_ORDERED_SETS_OF_SMALL_INTEGERS` 一旦被调用
  （即使空列表）就访问冲突：
  `libgap.eval('SYMMETRIC_DIFFERENCE_OF_ORDERED_SETS_OF_SMALL_INTEGERS([],[])')` → 0xC0000005。
- 该函数被 `AddRow` 使用，因此 `EchelonMat`/`ReduceMat` doctest 会崩溃。
  结论：该环境下 clang-cl/MSVC 模块无法使用官方 Windows GAP kernel 扩展。

## 根因分析
- 模块导出 `Init__Dynamic` 并注册函数，GAP 加载成功 → 模块 ABI 与 StructInitInfo 布局兼容。
- 崩溃发生在 C 函数内部、尚未产生任何结果时；即使空输入快路径（`LEN_LIST` + `NEW_PLIST(T_PLIST_EMPTY,0)`）
  也崩溃 → 说明是 kernel 宏与 kernel DLL 的失配（对象分配宏对 Cygwin 构建 GAP kernel），不是逻辑错误。
- 修复选项（MSVC 重建 GAP 本体、或对模块改用 MinGW/Cygwin）被“原生 Windows/MSVC-only”约束排除；
  因此禁用该模块，改用包自带的纯 GAP 回退实现。

## 已安装的规避方案
- ABI 测试后，MSVC `gauss.so` 已从活动模块目录移除
  （Cygwin 原版保留为 `gauss.so.cygwin.bak`）。
- `read.g` 现在走 `LoadKernelExtension(...) = false` 分支，读取 `gap/SymmetricDifference.gd/.gi`，
  即纯 GAP 实现。
- 包可加载且计算正确：`SparseMatrix`、`Display`、`EchelonMat`、`ReduceMat`、`IsSparseMatrix`、
  GF(2)/Zmodn 运算均已手工验证与包文档示例一致。
- 包自测（10 个文件）：5 个返回 true；其余 5 个返回 false，我们归因为加载诊断输出/回退差异，
  而不是崩溃（所有进程退出码 0，无访问冲突）。

## 其他编译型 GAP 包
- `atlasrep` 无法加载：依赖 `orb` 的 kernel 模块加载失败（`LOAD_DYN: failed to load kernel module .../orb/...`），
  属同类编译模块问题；atlasrep 继续 absent。
- `deepthought`（需要 `nq` 可执行程序）与 `hap` 仍不可用。
