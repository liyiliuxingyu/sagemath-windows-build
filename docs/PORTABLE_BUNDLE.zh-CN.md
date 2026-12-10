# 可搬移（可重定位）Windows SageMath 打包（T80）

中文翻译版。英文原版：[PORTABLE_BUNDLE.md](PORTABLE_BUNDLE.md)。

状态：**T80 已于 2026-12-08 实现并验证**（路径相对化启动器、根相对激活脚本、
包内路径修补、依赖清单、模拟路径搬移验证）。本文件取代
[PACKAGING_ASSESSMENT.zh-CN.md](PACKAGING_ASSESSMENT.zh-CN.md) 中描述的 T66
部分交付：启动器现已完全根相对化，并且 `env_sage_dev.bat`、`activate.d` 钩子及
meson-python editable 安装中的绝对路径由脚本改写，而不再原样携带。

本打包产物是**目录树**而非安装包。搬移方式是把整棵树复制到另一个绝对路径；
运行时使用的所有路径都从 `portable_sage.bat` 自身位置或可选的布局文件推导。

## 1. 交付文件

| 文件 | 用途 |
| --- | --- |
| `portable_sage.bat` | 可重定位启动器：推导包根、激活环境、运行 Sage。也支持 `--portable-info`。 |
| `portable/setup_portable.py` | 生成/铺装/校验脚本。子命令：`generate`、`stage`、`inspect`、`manifest`、`verify`。绝不修改开发源文件。 |
| `portable/verify_portable_sim.ps1` | 第 9 节验证记录的复现脚本。 |
| `portable/generated/` | `generate` 的参考输出：`env_sage_dev.portable.bat`、`activate.d/*.portable.bat`、`layout.txt`、`inventory.json`。 |
| `portable/layout.local.txt` | 开发者本机布局覆盖文件（绝对路径，**禁止随包分发**）。 |
| `portable/manifest/` | 依赖清单快照（生成时 373 个 conda 包、265 个 pip 包）。 |
| `portable/inventory_source.json` | 源目录树硬编码路径清单快照。 |
| `portable_sim_verify.log` | 模拟搬移验证的完整输出。 |
| `PORTABLE_BUNDLE.md`、`PORTABLE_BUNDLE.zh-CN.md` | 本文档（英文/中文）。 |

## 2. 包目录布局

```
<bundle-root>\                              (BUNDLE_ROOT)
├─ portable_sage.bat                        启动器，由 stage 复制
├─ env_sage_dev.portable.bat                根相对激活脚本，由 stage 复制
├─ sage-10.10\                              Sage 源码树（含 build\cp312）
│   └─ build\cp312\                         meson editable 构建（.pyd 与 meson-info）
├─ env\sage-dev\                            搬移后的 conda 环境
│   ├─ python.exe
│   ├─ Scripts\
│   ├─ Library\
│   └─ etc\conda\activate.d\                由 stage 安装的 *.portable.bat 钩子
├─ winports\                                外置原生工具（子集）
│   ├─ gap\  gap-msvc\                      GAP 运行时 + Windows 兼容层
│   ├─ graphviz\ tex-alt\ ffmpeg\ imagemagick\ jmol\   可选工具
│   ├─ ecl\  pkgs\maxima\ maxima\           Maxima 运行时
│   └─ …
├─ singular-port\                           本 port 目录树
│   ├─ install\                             Singular/factory 头文件与库（0.06 GB）
│   ├─ portable\                            setup_portable.py、layout.txt、manifest\
│   └─ portable_sage.bat
├─ data\                                    可选的 4d 多面体外置数据
│   └─ reflexive_polytopes\                 （源位置约 10.8 GB）
└─ tmp\                                     MSVC distutils 使用的短临时目录
```

默认布局由 `<bundle>\singular-port\portable\layout.txt` 描述：

```
SAGE=sage-10.10
ENV=env\sage-dev
WINPORTS=winports
DATA=data
```

值相对于包根；也接受绝对盘符路径（例如 `DATA=D:\sage-data`）。环境变量优先于
布局文件：`SAGE_PORT_SAGE_ROOT`、`SAGE_PORT_ENV_ROOT`、
`SAGE_PORT_WINPORTS_ROOT`、`SAGE_PORT_DATA_ROOT`。

开发者 checkout 使用 `portable\layout.local.txt`，而不要修改自动生成的
`layout.txt`；`stage` 绝不把 `layout.local.txt` 复制进包内，且 `verify` 在包内
发现它时会报失败。

## 3. 实测大小（2026-12-08）

| 目录树 | 大小 | 运行时是否必需 |
| --- | --- | --- |
| conda 环境 `sage-dev` | 实测 11.84 GB（并行任务仍在增长） | 是 |
| `sage-10.10` 源码 + editable 构建 | 4.89 GB | 是 |
| `winports\gap` | 3.06 GB | 是（GAP 接口） |
| `winports\tex-alt`（MiKTeX portable） | 1.35 GB | 仅 LaTeX/PDF 文档需要 |
| `winports\jmol` | 0.47 GB | 仅 3D 查看器需要 |
| `winports\ffmpeg` | 0.43 GB | 仅动画需要 |
| `winports\imagemagick` | 0.41 GB | 仅绘图格式转换需要 |
| `winports\graphviz` | 0.18 GB | 是（图绘制） |
| `winports\pkgs\maxima` | 0.16 GB | 是（Maxima 接口） |
| `winports\gap-msvc` | 0.14 GB | 是（GAP 加载兼容层） |
| `winports\ecl` + `pari-gcc` + 其他 | < 0.1 GB | 是 / 很小 |
| `singular-port\install` | 0.06 GB | 是（Singular CLI 资源） |
| `winports\sage-data\reflexive_polytopes` | **10.8 GB** | 否——保持外置 |

不含多面体数据的核心包：**≈ 23 GB**（env + Sage + 必需 winports 子集 + port 树）。
数据复制进包内则约 **≈ 34 GB**。请使用较短的包根路径（如 `D:\sage-bundle`），
这也有助于避免 `MAX_PATH` 问题；可搬移钩子把 `TMP`/`TEMP` 指向
`<bundle>\tmp`。

## 4. 制作安装包

以下命令均为 `cmd.exe` 命令，在拥有可用开发树的机器上执行。

### 4.1 复制四棵目录树（robocopy）

```bat
set "BUNDLE=D:\sage-bundle"

REM 1. 带 editable meson 构建的 Sage 源码树（4.89 GB）
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10" "%BUNDLE%\sage-10.10" /E /XD .git .pytest_cache __pycache__ /XF *.pyc /NFL /NDL /NP

REM 2. conda 环境（11.8+ GB）。先停止所有 Sage/conda/python 进程。
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev" "%BUNDLE%\env\sage-dev" /E /NFL /NDL /NP

REM 3. 必需的 winports 子集
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap"      "%BUNDLE%\winports\gap"      /E /NFL /NDL /NP
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc" "%BUNDLE%\winports\gap-msvc" /E /NFL /NDL /NP
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\graphviz" "%BUNDLE%\winports\graphviz" /E /NFL /NDL /NP
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ecl"      "%BUNDLE%\winports\ecl"      /E /NFL /NDL /NP
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima" "%BUNDLE%\winports\pkgs\maxima" /E /NFL /NDL /NP
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\maxima"   "%BUNDLE%\winports\maxima"   /E /NFL /NDL /NP
copy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\maxima_loader.lisp" "%BUNDLE%\winports\" >nul
REM 可选工具（确有需要才复制）：
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\tex-alt"     "%BUNDLE%\winports\tex-alt"     /E /NFL /NDL /NP
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ffmpeg"      "%BUNDLE%\winports\ffmpeg"      /E /NFL /NDL /NP
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\imagemagick" "%BUNDLE%\winports\imagemagick" /E /NFL /NDL /NP
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\jmol"        "%BUNDLE%\winports\jmol"        /E /NFL /NDL /NP

REM 4. port 树（跳过日志、临时目录、本机覆盖文件与缓存）
robocopy "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port" "%BUNDLE%\singular-port" /E /XD _tmp __pycache__ docs_build doctest_baseline_logs portable\generated /XF layout.local.txt /NFL /NDL /NP

mkdir "%BUNDLE%\tmp" 2>nul
```

注意：

* **不要**复制 `portable\layout.local.txt`，也**不要**复制
  `portable\generated` 参考输出——`stage` 会重新生成。
* 若需要多面体数据，可复制到 `%BUNDLE%\data`，或保持外置并在 `layout.txt`
  中设置 `DATA=..\sage-data` / 设置 `SAGE_PORT_DATA_ROOT`。
* 复制步骤只是普通文件复制，尚未改写任何路径。

### 4.2 生成可搬移脚本并铺装进包内

在复制**之后**运行 `stage`。任意 Python 3.9+ 均可；使用复制后的 env python 也可以：

```bat
"%BUNDLE%\env\sage-dev\python.exe" "%BUNDLE%\singular-port\portable\setup_portable.py" ^
    stage --bundle-root "%BUNDLE%"
```

`stage` 的工作（所有路径都由 `--bundle-root` 推导）：

1. 读取开发机的 `env_sage_dev.bat`，写出
   `<bundle>\singular-port\env_sage_dev.portable.bat`：硬编码的
   `CONDA_PREFIX`/`CONDA_PYTHON_EXE`/vcvars 行被替换为根相对逻辑与自动探测；
2. 改写两个含绝对路径的钩子 `zz_offline_tools.bat` 与
   `zz_singular_cli.bat`，生成
   `<env>\etc\conda\activate.d\*.portable.bat`；原文件改名为
   `*.bat.disabled`（内容保留，仅改后缀）；
3. 把启动器 `portable_sage.bat`、激活脚本、`portable\layout.txt` 与
   `setup_portable.py` 复制进包内 port 树；
4. 修补 `<env>\Lib\site-packages\_sagemath_editable_loader.py`，使内嵌的
   构建路径 `…\sage-10.10\build\cp312` 指向包内位置（备份：
   `*.portable-orig`）；
5. 修补 `<sage>\build\cp312\meson-info\intro-install_plan.json`：全部 4332 条
   绝对源码/构建路径改写为包内路径（备份：`*.portable-orig`）。这是 editable
   Sage 安装能从新位置导入的关键；
6. 写出 `<ports>\portable\manifest\`：`conda_manifest.txt`、
   `conda_explicit.txt`、`pip_manifest.txt`、`manifest_report.json`；
7. 写出 `stage_report.json`，列出每个动作。

`stage` 可重复执行：重跑会刷新生成的脚本、保留 `*.disabled` 钩子，且不会覆盖
已存在的 `*.portable-orig` 备份。用 `--force` 可强制覆盖已铺装脚本。

### 4.3 验证安装包

```bat
set "BUNDLE=D:\sage-bundle"

REM 结构检查：必需文件存在、无残留绝对源码路径
"%BUNDLE%\env\sage-dev\python.exe" "%BUNDLE%\singular-port\portable\setup_portable.py" ^
    verify --bundle-root "%BUNDLE%"

REM 显示启动器解析结果（不运行 Sage）
"%BUNDLE%\singular-port\portable_sage.bat" --portable-info

REM 冒烟测试
"%BUNDLE%\singular-port\portable_sage.bat" --version
"%BUNDLE%\singular-port\portable_sage.bat" -c "print(factor(2024)); print(Integers(7)(3)^100)"
"%BUNDLE%\singular-port\portable_sage.bat" -t path\to\a_test.py
```

预期：`verify` 打印 `RESULT: PASS`；`--portable-info` 打印包内路径，并对
`sage-10.10\sage`、`env\python.exe`、`winports`、`singular-port install`、
`SINGULAR_BIN`、`POLYTOPE_DATA_DIR` 显示 `OK`；`--version` 打印
`SageMath version 10.10 …`（本 port 实际只打印 `10.10`）。

## 5. 启动器参考

```bat
portable_sage.bat [sage 选项]
portable_sage.bat --portable-info      : 打印解析出的根路径 + 存在性检查
```

解析顺序：`SAGE_PORT_*` 环境变量 → `portable\layout.local.txt` →
`portable\layout.txt` → 包内探测（`env\sage-dev`、`envs\sage-dev`、
`native\miniforge3\envs\sage-dev`）→ 无（错误码 2）。

行为说明：

* 启动器**不会** `cd` 进 Sage 树：命令行中的相对路径按调用者当前目录解析。
* 它调用 `%CONDA_PREFIX%\python.exe -m sage.cli %*` 而不是 `sage.exe`。
  所有 pip/distlib 控制台脚本 `*.exe`（包括 `Scripts\sage.exe`）都会在其追加
  shebang 中嵌入绝对解释器路径，无法搬移；Python 模块入口行为等价且可搬移。
* `SAGE_PORT_VERBOSE=1` 显示被隐藏的激活输出；`SAGE_PORT_DRY_RUN=1`
  打印命令行而不运行 Sage。
* 退出码：Sage 返回 0；无法解析环境返回 2。

## 6. 路径改写规则

`setup_portable.py` 在所有生成的脚本中把源机器前缀替换为批处理变量（按最长前缀
优先；保留正斜杠变体）：

| 源前缀 | 可搬移替换 | 出现位置 |
| --- | --- | --- |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10` | `%SAGE_PORTABLE_SAGE_ROOT%` | 钩子、激活脚本 |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports` | `%SAGE_PORTABLE_WINPORTS_ROOT%` | 钩子 |
| `D:/sn/winports`（正斜杠，Lisp 路径） | `%SAGE_PORTABLE_WINPORTS_FWD%` | Maxima 钩子 |
| `D:\Users\…\envs\sage-dev` | `%CONDA_PREFIX%` | `zz_singular_cli.bat`、激活脚本 |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port` | `%SAGE_PORTABLE_PORTS_ROOT%` | `zz_singular_cli.bat` |
| `D:\t`（MSVC 短临时目录） | `%SAGE_PORTABLE_TMP%` | `zz_offline_tools.bat` |
| `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-data\reflexive_polytopes` | `%SAGE_PORTABLE_DATA_ROOT%\reflexive_polytopes`（可用 `POLYTOPE_DATA_DIR` 覆盖） | `zz_offline_tools.bat` |

这些变量由 `env_sage_dev.portable.bat` 依据自身位置（`%~dp0` → ports 目录 →
包根）一次性定义。铺装后的钩子还带有从 `%CONDA_PREFIX%\..\..` 重建的回退逻辑，
因此对默认布局的包直接 `conda activate` 也能工作。

源目录树中发现的硬编码引用（见 `portable/inventory_source.json`）：

| 位置 | 数量/内容 | 处理方式 |
| --- | --- | --- |
| `env_sage_dev.bat` | CONDA_PREFIX、CONDA_PYTHON_EXE、vcvars64 路径 | 重新生成的激活脚本 |
| `env\etc\conda\activate.d\zz_offline_tools.bat` | 7 处 winports/sage 路径 + `D:\t` | `zz_offline_tools.portable.bat` |
| `env\etc\conda\activate.d\zz_singular_cli.bat` | env python + port install 路径 | `zz_singular_cli.portable.bat` |
| 标准 conda 钩子（flang、openssl、pkg-config、libxml2） | 已相对 `CONDA_PREFIX` | 保持不动 |
| `_sagemath_editable_loader.py` | 1 处内嵌构建路径 | 由 stage 修补 |
| `build\cp312\meson-info\intro-install_plan.json` | 4332 条绝对路径（1.04 MB） | 由 stage 修补 |
| `Scripts\*.exe` 控制台脚本 | 108 个 exe 中 34 个嵌入绝对 shebang（随 pip 安装增长） | **不修补**——改用启动器 / `python -m …` |
| `*.pth` 文件 | 无绝对路径 | 无需处理 |

## 7. 数据外置

4d 自反多面体数据（10.8 GB）刻意不放入核心包。支持三种方式：

1. **放入包内**（最简单，+10.8 GB）：把
   `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-data\reflexive_polytopes` 复制到
   `<bundle>\data\reflexive_polytopes`，无需其他操作。
2. **放在包旁边**（分发推荐）：把数据复制到
   `D:\sage-data\reflexive_polytopes`，并在
   `<bundle>\singular-port\portable\layout.txt` 中设置 `DATA=..\sage-data`。
   只要同级目录位置不变，包仍可整体搬移。
3. **已安装在别处**：启动前设置 `SAGE_PORT_DATA_ROOT`（或直接设置
   `POLYTOPE_DATA_DIR`），例如 `set SAGE_PORT_DATA_ROOT=D:\data\sage-data`。

没有数据时 Sage 仍可正常使用，仅多面体自反数据库相关功能会报"找不到数据"。

## 8. 依赖清单与 conda-pack

`portable/manifest/` 包含：

* `conda_manifest.txt` —— 373 个包（名称、版本、build、channel、subdir、
  精确 URL），直接解析 `env\conda-meta`，不调用 conda/mamba；
* `conda_explicit.txt` —— `@EXPLICIT` 规格文件，下游用户可用
  `conda create -p <dir> --file conda_explicit.txt` 重建（本项目自身不使用
  conda/mamba）；
* `pip_manifest.txt` —— 265 个 pip 安装的发行包名称与版本；
* `manifest_report.json` —— 计数。

这是**记录**而非重建机制：实际包内携带复制好的 env。未来正式分发时推荐的升级
路径是 `conda-pack`（本项目规则允许 `pip install conda-pack`）并在目标目录执行
`conda-unpack`：它能修复普通文件复制无法修复的二进制内嵌前缀。当前包刻意不调用
conda-pack，以便在没有网络/conda 安装的机器上也能制作；`setup_portable.py`
改为修补两个基于文本的路径载体（editable 加载器、meson 安装计划），启动器则避开
控制台脚本 shim。

## 9. 验证记录（2026-12-08）

复现脚本：`portable\verify_portable_sim.ps1`；完整日志：
`portable_sim_verify.log`。脚本在
`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\portable-sim\first\bundle` 构造一个假包（桩 `python.exe`、桩 Sage
树、带真实绝对路径的桩 editable 加载器/安装计划），对其运行 stage，然后把整个包
复制到 `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\portable-sim\second\deeper\bundle` 并重复检查。

关键结果（全部断言 PASS，末行 `RESULT: PASS`）：

* stage：退出码 0；`env_sage_dev.portable.bat` + 2 个钩子 + 启动器安装完成；
  editable 加载器被修补到 `<bundle>\sage-10.10\build\cp312`；meson 安装计划
  "2 path(s) rewritten"（桩文件有 2 条路径；真实文件有 4332 条）；
* 假包上的启动器 dry-run：所有根都解析到包内（`root = …\first\bundle`、sage、
  env、winports、data），命令为
  `"…\env\sage-dev\python.exe" -m sage.cli …`，输出中不出现 `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn` 或
  `D:\Users\liyi` 路径；
* 可搬移激活脚本：`CONDA_PREFIX`、`SAGE_PORTABLE_*`、`SINGULAR_BIN`、
  `SINGULARPATH`、`POLYTOPE_DATA_DIR`、`GAP_PREFIX`、`MAXIMA_FAS`、
  `SAGE_DOC_SRC` 全部指向包内；Maxima 正斜杠路径保持为
  `…/winports/maxima_loader.lisp`；
* 把包移动到 `second\deeper\bundle` 后，启动器解析新路径，不再使用旧路径；
* `setup_portable.py verify` 在搬移后的包上输出 `RESULT: PASS`；在包内植入
  `layout.local.txt` 后能正确返回 FAIL；
* 真实开发机（未改动目录树）：`portable_sage.bat --portable-info` → 退出码 0，
  所有检查 OK；`portable_sage.bat --version` → 退出码 0 并打印 `10.10`。

## 10. 局限与注意事项

1. **控制台脚本不可搬移。**  `Scripts\*.exe` 中有 34/108 个启动器嵌入绝对
   解释器路径（pip/distlib 格式）。搬移后 `sage` 命令本身受影响；请使用
   `portable_sage.bat`（或 `python -m sage.cli`）。其他控制台工具（cmake、
   ctest、sphinx-build 等）在包内可能失效；确有需要可在包内重装相应 pip 包。
2. **不支持在搬移后的 env 上直接 `conda activate` 作为入口。** 标准 conda 钩子
   相对 `CONDA_PREFIX` 工作；自定义钩子带默认布局回退
   （`CONDA_PREFIX%\..\..`），但非默认布局或单独移动 env 时会失效。请始终使用
   `portable_sage.bat`。
3. **搬移后不能重新构建。** `build.ninja`、`meson-private\`、
   `compile_commands.json` 仍含源码路径。meson-python 加载器检测到
   `build\cp312\meson-info\sage-skip-rebuild` 后只使用（已修补的）安装计划；
   在搬移后的包中执行真正的 `meson compile` 不受支持。
4. **MSVC 在运行时是可选的。**  `env_sage_dev.portable.bat` 自动探测
   `vcvars64.bat`（vswhere + 标准 2019/2022 路径）；可用 `SAGE_PORT_VCVARS`
   覆盖，或在不编译 Cython/扩展时忽略。
5. **路径长度。**  保持包根较短；MSVC distutils 临时文件与部分工具链仍受
   `MAX_PATH` 限制。可搬移钩子把 `TMP`/`TEMP` 设为 `<bundle>\tmp`。
6. **数据外置**（第 7 节）。不含数据的包约 23 GB。
7. **仅 Windows、win-64。**  本 port 面向原生 Windows 与 MSVC 构建的原生库；
   必须使用 `robocopy`（对 conda env 的属性保留优于资源管理器拖拽）。
8. **复制 env 时确保无进程占用。**  `robocopy` 前停止 Sage/python/conda 进程，
   否则 `.pyd`/`.dll` 可能被锁定或复制不一致。
9. **大小是快照。**  env 仍在被其他 T 任务扩充（T80 期间有新增 pip 包）；复制后
   重新运行 `inspect` / `manifest` 获取当前数字。
10. **没有安装包。**  Inno Setup/WiX 仍属未来工作（见 PACKAGING_ASSESSMENT.md）。

## 11. 故障排查

* 出现 `[portable] ERROR: could not resolve a usable conda environment` →
   运行 `portable_sage.bat --portable-info` 查看 `env root` 行；设置
   `SAGE_PORT_ENV_ROOT` 或修正 `layout.txt`。
* Sage 静默崩溃或打印 GAP "Syntax warning" → 该警告是本 port 上 GAP 4.16 的已
   知消息，无害；真正的失败请用
   `SAGE_PORT_VERBOSE=1 portable_sage.bat -c "1"` 并检查激活输出。注意：在本 port
   上通过管道捕获 Sage stdout 可能导致 Python 崩溃；请改为重定向到文件
   （`portable_sage.bat --version > out.txt 2>&1`）。
* `verify` 对安装计划报 `STALE` → 重新运行 `stage`（计划由 stage 修补；手工复制
   但未运行 stage 的包会保留源码路径）。
* 导入错误中提到 `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10` → 未运行 stage 或 editable 加载器未修补；
   重新 `stage` 并检查 `stage_report.json`。
* 多面体数据错误 → 见第 7 节。

## 12. 未来发布时的验证命令

```bat
set "BUNDLE=D:\sage-bundle"
"%BUNDLE%\env\sage-dev\python.exe" "%BUNDLE%\singular-port\portable\setup_portable.py" verify --bundle-root "%BUNDLE%"
"%BUNDLE%\singular-port\portable_sage.bat" --portable-info
"%BUNDLE%\singular-port\portable_sage.bat" --version > "%TEMP%\portable_version.txt" 2>&1
type "%TEMP%\portable_version.txt"
"%BUNDLE%\singular-port\portable_sage.bat" -c "print(2+2)" > "%TEMP%\portable_smoke.txt" 2>&1
type "%TEMP%\portable_smoke.txt"
```
