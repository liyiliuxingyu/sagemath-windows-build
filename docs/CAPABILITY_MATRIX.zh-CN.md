# 能力矩阵摘要（中文版）

完整生成的英文矩阵：[CAPABILITY_MATRIX.md](CAPABILITY_MATRIX.md)（由
`build_capability.py` + `format_capability.py` 生成）。本文件是中文摘要。

## 最近基线
- features 总数：**139**
- present：**105**
- absent：**34**
- errors：**0**

## present 示例（已可用）
核心库：bliss、cddexec_gmp、coxeter3、libhomfly、flint/ntl/pari/singular/m4ri、
gap（含 GAP doctest）、ecm、fpylll、pplpy、pynormaliz、nauty、igraph、pycosat、
primecountpy、4ti2、lrs、gfan、latte_int、msolve、topcom、lrslib、lrcalc_python、
cvxopt、数据库（Cremona/Jones/KnotInfo/Matroids/polytopes/…）、
gap_package_design/polenta 等纯 GAP 包。

## absent 分类（34 项）
### 外部程序/商业软件（不移植）
magma、maple、mathematica、matlab、octave、scilab、macaulay2、mathics、fricas、
giac、rpy2、gurobi、cplex、32_bit。

### 需要原生移植的重型 C/C++ 库
brial、csdp、flatter、plantri、buckygen、benzene、rankwidth、
sage.libs.linbox（linbox/givaro/fflas 栈）、sage.libs.giac、khoca、kenzo、
lrslib(已补)、snappy、regina。

### 数据/基础设施
sloane_database、jupymake、sage_numerical_backends_coin、rubiks、ptyprocess（POSIX-only）。

### GAP 编译型包
gap_package_atlasrep、gap_package_hap（需要动态模块支持，当前 GAP 构建不支持）。

## 维护
重新生成：
```bat
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port
python build_capability.py
python format_capability.py
```
