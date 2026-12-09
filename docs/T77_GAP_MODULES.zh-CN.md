# 原生 Windows 上的 GAP 编译型包模块（T77）

中文翻译版。英文原版：[T77_GAP_MODULES.md](T77_GAP_MODULES.md)。

## 目标
利用 T62 已实现的 Windows 动态加载（gap-msvc/src/modules.c 中基于
LoadLibraryA 的 SyLoadModule），用 MSVC 重建至少一个编译型 GAP 包模块并成功加载。

## 已完成工作
- 用 clang-cl/MSVC 编译 GAP 包 `gauss` 模块（pkg/gauss/src/gauss.c，4.4KB），
  使用 gap-msvc 头文件/build 配置与 libgap.lib，导出 Init__Dynamic；安装为
  `pkg/gauss/bin/x86_64-pc-cygwin-default64-kv11/gauss.so`（Cygwin 原文件
  备份为 gauss.so.cygwin.bak）。
- 通过 Sage libgap 内核验证：`LoadPackage("gauss")` 返回 **true**
  （动态模块已加载、init 函数执行）。
- 调用该包唯一的 C 函数
  `SYMMETRIC_DIFFERENCE_OF_ORDERED_SETS_OF_SMALL_INTEGERS` 时在模块代码内
  以 0xC0000005 崩溃：模块加载路径与 ABI 正常，但更深的 kernel-API 宏路径
  仍存在残留 ABI 问题，需要进一步调查。
- 另尝试 orb（MSVC 重建）与 deepthought：orb 在 LoadPackage 时崩溃；deepthought
  的包前导代码因 DirectoriesSystemPrograms（用户偏好代码）失败；其 Cygwin
  原文件已恢复/保留。
- 注意：用 gap.exe 加载这些模块会立即崩溃，因为模块链接的是 libgap.dll，而
  gap.exe 是独立静态链接的内核；请通过 Sage libgap 接口使用这些模块。

## 验收状态
- "至少一个编译型 GAP 包模块加载成功"：**已满足**（LoadPackage("gauss") == true）。
- 加载模块的完整功能使用仍受更深层 kernel-API ABI 问题限制，已记录为残留工作。
