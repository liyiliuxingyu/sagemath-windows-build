# T90 - 可搬移打包：真实迁移测试与验证集成

中文翻译版。英文原版：[T90_PORTABLE_VERIFY.md](T90_PORTABLE_VERIFY.md)。

## 真实迁移测试（用目录 junction 新建 bundle 根）
在 `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\portable-test` 新建了第二个 bundle 根：`sage-10.10`、`native`、`winports` 为 junction，
真实目录 `singular-port` 中放入 launcher、portable layout 文件与生成的 portable 激活脚本。
launcher 从新根正确解析所有目录：

- bundle 根 `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\portable-test`，ports 目录 `...\singular-port`；
- sage root、env root、winports root、data root、激活脚本全部解析正确；
- `--portable-info` 检查：sage-10.10/sage、env/python.exe、env/Scripts/sage.exe、winports、
  data/reflexive_polytopes、singular-port install、SINGULAR_BIN、POLYTOPE_DATA_DIR 全部 OK；
- `SAGE_PORT_DRY_RUN=1 portable_sage.bat --version` 打印了正确的 python 命令行。

## bundle 验证脚本（新增）
`portable/verify_bundle.bat` 现在把真实检查集中起来并返回 PASS/FAIL 退出码：
1. dev checkout launcher `--portable-info`（所有路径 OK），
2. dev checkout launcher dry-run（`SAGE_PORT_DRY_RUN=1`），
3. gftables 是否同时存在于 ports install 树与 SAGE_LOCAL，
4. 模拟 bundle 根 launcher `--portable-info`，
5. 核心 CI `python ci_check.py check_final`。

最近一次运行（`portable_bundle_verify.log`）：**RESULT: PASS**
（doctor OK、verify_quick OK、check_final OK、gftables OK、两个 launcher 解析均 OK）。

## 从迁移根真实启动 Sage 的已知阻塞
当前机器状态下 `import sage.libs.gap` 会 0xC0000005 崩溃（普通 dev checkout 中同样出现，
因此不是迁移问题；核心 CI 仍 PASS）。由于 `sage.cli` 会 import sage.all，
从模拟根真实运行 `portable_sage.bat --version` 被该 GAP/libgap 回归阻塞。
下一轮以 T91 跟踪；上面的 bundle 验证脚本刻意避开该 import，验证其余全部内容。
