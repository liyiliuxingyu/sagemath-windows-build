# Windows 打包/分发评估（T66）

中文翻译版。英文原版：[PACKAGING_ASSESSMENT.md](PACKAGING_ASSESSMENT.md)。

## 现状
当前 port 是工作目录布局，不可直接搬移分发：
- Sage 源码/构建：`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10`（editable meson-python 构建 `build/cp312`），
- conda 环境 `sage-dev`：`D:\Users\liyi\...\envs\sage-dev`（约 3-4 GB），
- 原生库/工具：`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports`（GAP、PARI、MiKTeX、graphviz、lrslib、TinyTeX 等），
- 外置数据：`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\sage-data`（4d 多面体数据约 11 GB），
- port 脚本/文档：`D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port`。
`env_sage_dev.bat`、activate.d 钩子、editable loader 与多个构建脚本中均为硬编码绝对路径。

## 可选方案
1. **便携目录（推荐短期方案）**：复制三棵目录树（Sage 构建、env、所需 winports 子集），
   用 setup 脚本重写路径，提供启动器（portable_sage.bat）。4d 数据可外置/按需。
   可行，但产物为多 GB 且需手工路径修补。
2. **安装包（Inno Setup / WiX）**：需要可重定位的 conda env 与干净依赖清单，本轮不做。
3. **从源码重装**：对用户太慢，不推荐。

## 本轮交付
- `portable_sage.bat` 启动器：从自身位置推导根目录，设置 CONDA/PATH/MSVC 环境后转调 `sage`。
- 本评估文档（含所需目录布局与注意事项）。

## 建议
真正分发前：把 env_sage_dev.bat 与 activate.d 脚本改为路径相对、用 conda-pack（或 lock 文件重装）
打包 env、只带必要的 winports 工具、数据保持外置。作为后续工作跟踪。
