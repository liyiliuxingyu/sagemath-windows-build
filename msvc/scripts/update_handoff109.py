p = r'D:\\sn\\singular-port\\HANDOFF.md'
t = open(p, encoding='utf-8').read()
bullet = '- **轮3（STATUS 109）**：T62 GAP 动态模块**基础设施已实现**——GAP 4.16.1 源码下载到 gsrc；patch gap-msvc/src/modules.c 增加 Windows LoadLibrary/GetProcAddress 分支并重链 libgap.dll+gap.exe；新 DLL 复制到所有 GAP pyd 旁（旧版 .bak 备份）；验证 LoadDynamicModule(hello_win.dll) 成功且 GAP 正常（Size(SymmetricGroup(5))=120）；atlasrep 现已能进入加载步骤但官方 runtime 的 orb.so 是 Cygwin 二进制（LoadLibrary 失败）；尝试 MSVC 重编 orb 后加载崩溃(0xC0000005)，已回滚，记录为逐包 ABI 工作。T65：SnapPy 3.3.2（含 snappy_manifolds 等）pip 安装成功、import 正常。T64：TeX Live install-tl 从 aliyun CTAN 下载并在后台安装（尚未完成）。T59 batch3 继续后台跑。'
if '轮3（STATUS 109' not in t:
    t = t.rstrip() + chr(10) + bullet + chr(10)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('HANDOFF updated')
else:
    print('already present')