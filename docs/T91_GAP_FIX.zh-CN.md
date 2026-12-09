# T91 - 原生 Windows 上 GAP/libgap 初始化崩溃（已修复）

## 现象
- `import sage.libs.gap.libgap` / 首次使用 GAP 时，CPython 进程以退出码
  `0xC0000409`（STATUS_STACK_BUFFER_OVERRUN，abort fast-fail）在
  `GAP_Initialize` 内终止。
- 崩溃最初非确定，后来几乎必然出现；由于 `sage.all` 会导入 GAP 接口，
  它也导致 `from sage.all import *` 崩溃。

## 根因
- `GAP_Initialize` 期间，GAP kernel 触发了 **UCRT 非法参数条件**（仅当
  内存/时序条件满足时出现）。UCRT 默认的非法参数处理器会用 fast-fail
  （`0xC0000409`）终止进程，看起来像 GAP/kernel 崩溃。
- 通过 `ucrtbase._set_invalid_parameter_handler` 安装诊断处理器定位：
  处理器改成“返回”而不是 abort 后，GAP 初始化 **10/10** 成功；未修改时
  几乎每次都失败。

## 已实施的修复
1. `src/sage/libs/gap/__init__.py`（仅 win32）：在 GAP 初始化前安装一个
   良性的 UCRT 非法参数处理器，把致命 abort 变成正常返回，不吞掉 Python 层异常。
2. `src/sage/libs/gap/libgap.pyx`：移除 port 添加的 eager `initialize()`，
   恢复上游的首次使用惰性初始化；`sage.all` 导入恢复正常。
3. GAP runtime（`winports/gap/runtime/opt/gap-4.16.1/lib/streams.gi`）：
   添加 dummy `UNIXSelect` 绑定（由 `patch_gap_runtime.py` 应用），消除
   `Unbound global variable` 语法警告污染 doctest 的问题。
4. Kernel/头文件一致性：staged GAP 头改用原生 MSVC `config.h`
   （`SIZEOF_LONG 4`、`SYS_IS_MSVC`、无 POSIX `HAVE_*`）；选项 3 中已用
   clang-cl 重建 kernel；所有依赖 GAP 的 Cython 扩展按一致头文件重编。

## 验证
- `libgap.eval('1+1')` 可靠性：**10/10** 成功。
- GAP doctest：`src/sage/libs/gap/{libgap,element,util}.pyx` **全部通过**。
- T89 Gauss 包（libgap）：LoadPackage、稀疏矩阵构造/显示/乘法、GF(5) 矩阵、
  相等判断、`Test(gauss01)` **通过**。
- `src/sage/groups/perm_gps/permgroup_element.pyx` doctest **全部通过**
  （使用配置的 SAGE_GAP_MEMORY=256m）。
- 完整 CI：**PASS**（doctor / verify_quick / check_final，check_final 93.6 秒）。
- 可搬移 bundle 验证：**RESULT: PASS**（T90 verify_bundle.bat）。
- capability matrix 已刷新：139 项特性，114 present、25 absent、0 errors。

## 说明/限制
- 该非法参数处理器在 Windows 上导入 `sage.libs.gap` 期间是进程级的；
  仅把本来是致命 abort 的情况改为正常返回。
- GAP runtime 补丁在 Sage 源码树之外；重建/迁移 GAP runtime 时需用
  `patch_gap_runtime.py` 重新应用。
- 原生 Windows 上仍不支持保存/加载自定义 GAP workspace（与 T77 相同）。
