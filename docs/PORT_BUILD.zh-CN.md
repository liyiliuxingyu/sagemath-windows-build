# 原生 Windows Sage 10.10 移植 - 构建与验证工具包

中文翻译版。英文原版：[PORT_BUILD.md](PORT_BUILD.md)。

本目录包含 SageMath 10.10 原生 Windows（MSVC）移植的工作状态。权威文档是
[STATUS.md](STATUS.md) 与 [HANDOFF.md](HANDOFF.md)；本文件是可复现的简短入口。

## 环境

* 先激活环境：`D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\condabin\activate.bat sage-dev`
  （该环境的 activate.d 钩子会加入 graphviz、MiKTeX、GAP 数据、POLYTOPE_DATA_DIR、SAGE_DOC、MESONPY_EDITABLE_SKIP）。
* Sage 以 meson-python editable 形式构建在 `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312`。`MESONPY_EDITABLE_SKIP`
  钩子阻止 editable finder 在 `import sage` 时运行 `meson compile`。
* 依赖不使用 mamba/conda 安装：C/C++ 库用 MSVC 2019 BuildTools 构建，纯 Python 包可用 pip 安装，
  conda 包只下载解包（conda_fetch.py）。

## 常用命令

    python port.py doctor            # 工具链检查（快）
    python port.py verify --quick    # 导入 Sage、检查 features
    python port.py verify --full     # 全量功能回归（慢）
    python port.py build             # 增量重编（run_fullbuild.bat）
    python port.py clean             # ninja clean build/cp312
    python port.py docs --name en/faq
    python port.py pdf --name en/faq

兼容保留的 .bat：run_fullbuild.bat、run_final_verify.bat、build_docs_batch.py、t20_pdf_all.py。

## 重建配方

* 纯 Python 修改：无需重建（editable install）。
* 包内新增 Python 模块：加入该包 `meson.build` 的 `py.install_sources(...)`，然后 `python port.py build`（reconfigure）。
* Cython / C/C++ 源码：修改后 `python port.py build`。
* 新增可选 C 库：用 MSVC 构建到 `D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\<lib>`（include/ + lib/），在相关 meson.build 加
  Windows `declare_dependency`，把运行时 DLL 复制到 `<env>\Library\bin`，再重建。

## 验证

* `python port.py verify --quick` 必须打印 Sage 版本，且 libhomfly / coxeter3 features 为 True。
* 能力清单可用 `feature_inventory.py` 重新生成（最近数字见 STATUS.md）。
* 全量回归 `run_final_verify.bat` 检查主要 absent/present features 并冒烟测试关键功能；
  也是 T32（能力矩阵）使用的脚本。

## 常见坑

完整列表见 HANDOFF.md 第二节。常见：editable finder 重建循环、生成的 `sage/config.py` 中 Windows
路径转义（需 raw string）、MiKTeX 字体映射、pthreads-win32 头文件需在 4ti2 兼容头之前、
MSVC 替代记号（not/and/or）。


### gftables 后处理

重建 libSingular / 重装 Sage 构建后，请运行：

    cmd /c D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install_gftables.bat

或直接使用 run_verify.bat（会在检查前自动调用）。若缺少这些表，GF(2^n) 的
doctest 会在 factory/gfops.cc 处 0xC0000409 中止。

