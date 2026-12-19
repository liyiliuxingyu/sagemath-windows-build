# GitHub Releases 分类指南（2026-12-19）

本仓库的 GitHub Releases 已按三种构建线分类（另保留 2 个历史归档）：

| 类别 | Release 链接 | 内容 | 适合 |
|---|---|---|---|
| **MSVC** | https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/wheel-msvc-numpy255-2026-12-13 | SageMath 10.10 for CPython 3.12 / 3.13 / 3.14 / 3.15（`win_amd64` mega wheel ×4 + primecountpy） | 官方 python.org CPython |
| **MinGW** | https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/mingw64-sage-11.0rc0-2026-12-16 | SageMath 11.0rc0：MinGW CPython 3.12/3.13/3.14/3.15 wheel、portable 7z、setup.exe、3 个 runtime zip；另含 3 个 11.0rc0 win_amd64（MSVC-CPython）wheel | 最新版 / MinGW-w64 UCRT64 Python |
| **QEMU** | https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/sagemath-11.0rc0-qemu-2026-12-18 | QEMU 便携虚拟机：Ubuntu 24.04.5 + Wine 9.0 运行 11.0rc0 MinGW 完整版（4 个 7z 分卷） | 免安装、零配置 |
| 归档 | https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/mingw64-sage-2026-12-11 | 旧版 passagemath 10.8.15 便携包 | 历史参考 |
| 归档 | https://github.com/liyiliuxingyu/sagemath-windows-build/releases/tag/backups-2026-12-09 | 工程备份分卷 | 历史参考 |

## 已合并/删除

- `wheel-multiabi-msvc-2026-12-12` —— 与 MSVC release 内容完全相同（同 4 个 wheel），已合并删除。
- 旧版 MSVC releases：`wheel-cp315-msvc-2026-12-12`、`wheel-multiabi-2026-12-10`、`wheel-2026-12-09` —— 已删除。
- 旧 `*.7z.*` 分卷（GAP 修复前打包）与 `SHA256SUMS_new.txt` 等残留资产 —— 已删除。

## MSVC 当前 wheel（SHA-256）

| Python | wheel | SHA-256 |
|---|---|---|
| 3.12 | `sagemath-10.10-cp312-cp312-win_amd64.whl` | `6fd49ce1ed7c4d5e3e729736094afecb7336af5336fdfc4237b6fc479829d68e` |
| 3.13 | `sagemath-10.10-cp313-cp313-win_amd64.whl` | `15a93f4f2fb0f2181cdf74ad9f56fcf8fc09c4d32f0338f859f4d89575e44cf4` |
| 3.14 | `sagemath-10.10-cp314-cp314-win_amd64.whl` | `a2e79f67e0167106cbd7486eb7edb031314a6f1c8ede282c753ca09595ee0caf` |
| 3.15 | `sagemath-10.10-cp315-cp315-win_amd64.whl` | `6ed11ac2017c22335cb3ca1cdffa81559a65f62fbc851401e393ecd63a3139e6` |
| 3.15 附加 | `primecountpy-0.2.1-cp315-cp315-win_amd64.whl` | `753d9545cf25229b0450b98bf2cae02c648081de4b906ab7e4b092ea70ccad12` |

## 乱码修复记录（2026-12-19）

- `wheel-msvc-numpy255-2026-12-13` 与 `wheel-multiabi-msvc-2026-12-12` 的 release 正文原本是 JSON 转义后的数组字符串（含 PowerShell 对象垃圾），已重建为干净 Markdown。
- 仓库 `README.md` 曾有一处 U+FFFD 损坏字符（“complete** � single”），已改回 `—`。
- 此前已修复：`README.md` 中文段 UTF-8→CP1252 双重编码（整段乱码）、`mingw/11.0rc0/MINGW64_FULL_SAGE_PLAN.md` 同类乱码。
