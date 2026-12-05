# 子过程目录

[主流程](README.md)给出的各入口在本页的表中有确定地址。每条地址记录关联一个子程序体。按地址进入其指令体时，把所在表记为 `P`，把实际地址记为 `here`，把参数记为 `a`。同一子程序体可能安装在许多地址，调用表中列出的地址即可。所有可到达的调用都在本目录中。

## 逐条执行

~~~text
Invoke(P,i,a):
    if P is Refinement2 and i = 0: return Refinement(2,a)
    if P is Refinement64 and i = 0: return Refinement(64,a)
    if P is F and (i = 0 or i = 5000040):
        [decided, result] ← InvariantSource(a[1])
        if decided: return result
    find address i in the address table of P
    if it is the empty slot F[3802000]: return []
    read its body number T
    evaluate the statements of T with P, here=i, and a
    return the value of its return statement

primitive(j,a):
    read the pair [Q,i] at slot j in the current table P's primitive list
    return Invoke(Q,i,a)

InvariantSource(S):
    [k,G,active,x,y,...] ← S
    if len(G[1]) > k*k+1: return [0,[]]
    for g in G[1] and i from 0 through k-1:
        if active[i] and x[g[i]] ≠ x[i]: return [0,[]]
    for i from 0 through k-1:
        if active[i] and x[i] ≠ y[i]: return [1,[]]
    return [1,[[0,...,k-1],G]]
~~~

`P[i](v)` 表示 `Invoke(P,i,v)`。每层调用有自己的局部变量。参数和列表按写出的顺序求值，列表值不可变。`let v = e in b` 先求 `e`，再在新增变量 `v` 的环境中求 `b`。`if_value(c,x,y)` 和条件表达式只有被选中的一侧求值。条件为非零时选第一侧。

`len` 取得列表项数。`at(a,i)` 等于 `a[i]`，为从零起的索引。`concat(a,b)` 接续两个列表。`is_number` 对单个自然数返回 1，对列表返回 0。`add, sub, mul, div, mod, lt, eq` 分别是加、截断减、乘、整除、余数、小于和相等，常用中缀符号含义相同。自然数减法截断在零，`a div 0 = 0`，`a mod 0 = a`。比较结果为 0 或 1。整数矩阵项编码成 `[负号位, 绝对值的二进制位]`，二进制位从低位起。零的位表为空。整张矩阵由这些项的行列表组成。

`N0 = 1073741824`，`E_degree = 26000`。主表在 `graph_entry = 5000173` 开始图入口。`F[0]` 是一般字符串入口，`F[347]` 是把全图转成一般字符串的入口，`F[5000040]` 是有界度字符串入口。字符串入口的参数先放度数，再放正文所述状态。调用一般图包装时，参数为 `[6, 图输入列表]`。

每行地址表先给一个起始整数，后续每一列代表下一个地址。`T123` 指编号 123 的子程序体。空格点号以及未出现的地址都无可到达的非空程序体。`F[3802000]` 是原布置明确返回空值的步骤。目录以四个入口及其调用闭包为范围。

`InvariantSource` 仅在生成元都保持活动域的源色时直接给答案。它们生成的全群也保持源色，此时目标必须逐点等于源色，非空答案就是整个允许群。这个检查在球层只有空槽或存在大量无效置换时省掉枚举，额外工作至多为状态显式大小的多项式。

## 主表的底层操作槽

| `F` 中的槽 | 调用 | 参数与结果 |
| --- | --- | --- |
| 0 | `Pointwise[56]` | `[G,固定点列表]`，返回稳定子生成元 |
| 1 | `Membership[52]` | `[G,置换]`，返回成员位 |
| 2 | `Preimage[0]` | `[原域大小,拼接的图作用群,像子群]`，返回完整原像生成元 |
| 3 | `Factor[0]` | `[G,N,x]`，其中 `G` 正规化 `N` 且 `x in G*N`，返回 `g in G` 使 `g^-1*x in N` |
| 4、7 | `Blocks[0]` | 传递群，返回一组最大真不变分块的标签 |
| 5 | `Order[60]` | 群，返回阶 |
| 6 | `Cameron[0]` | 本原群在至少 25 点的作用，返回 `[0]`、`[2]` 或 `[1,m,k,r,E]`，后者给出坐标中的子集表示 |
| 8 | `Derived[0]` | 群，返回导出子群生成元 |
| 9、11、12、13 | `NormalClosure[0]` | `[G,H]`，返回 `H` 在 `G` 中的正规闭包生成元 |
| 10 | `IntersectNormalized[0]` | `[G,N]` 且 `G` 正规化 `N`，返回交的生成元 |
| 14 | `Solvable[12]` | `[G,H,x]` 且 `G` 可解，返回 `0` 或 `[y,L]`，表示 `G*x` 与 `H` 的交 |
| 15 | `Hermite[151]` | `[行数,列数,A]`，满列秩整数矩阵，返回 `[U,H]`，使 `U*A=H` |
| 16 | `Smith[227]` | `[阶,A]`，非奇异整数方阵，返回 `[U,D,V]`，使 `U*A*V=D` |
| 17 | `Word[52]` | `[G,已知成员]`，返回 `[1,指令列表]`，指令为取一条生成元、求逆或求积 |
| 18 | `Vector[0]` | `[G,p,生成元矩阵列表,v]`，其中素域上的像可解，返回固定 `v` 的群生成元 |
| 19、20 | `Refinement64[0]`、`Refinement2[0]` | `[零表,源元组色,目标元组色]`，返回两份共同色的[细化](refinement.md) |
| 21 | `CameronDegree[0]` | 已通过度参数识别前提的本原群，返回 `[1,m,k,r,E]` |

`Cameron` 的标签 0 对应直接阶判定，标签 2 对应其子集参数超出可快速识别的范围。向量入口的矩阵列表按输入中的非占位生成元顺序排列。字程序的生成元编号也从非占位列表开始，依次解释 `[0,i]`、`[1,j]`、`[2,j,k]` 为原生成元、已有值的逆、已有两个值的乘积。

## 这些表内部的槽

每一行从槽 0 起顺序编号。

| 当前表 | 按槽的调用地址 |
| --- | --- |
| `Preimage`、`IntersectNormalized` | `Pointwise[56]` |
| `Factor` | `Word[52]` |
| `NormalClosure` | `Membership[52]` |
| `Derived` | `NormalClosure[0]` |
| `CentralizerNormal` | `Membership[52]`，`Pointwise[56]`，`Preimage[0]` |
| `Cameron` | `Order[60]`，`Pointwise[56]`，`NormalClosure[0]`，`Derived[0]`，`CentralizerNormal[0]`，`Johnson[0]` |
| `CameronDegree` | 与 `Cameron` 前五项同序，槽 5 调 `JohnsonDegree[0]` |
| `Solvable` | `Pointwise[56]`，`Preimage[0]`，`Blocks[0]` |
| `Vector` | `Membership[52]`，`Pointwise[56]`，`Blocks[0]`，`NormalClosure[0]`，`Derived[0]`，`Word[52]` |

`CentralizerNormal` 取 `[G,N]`，返回 $G$ 中逐元素中心化 $N$ 的生成元。两个 `Johnson` 表都以 `[G,m,k]` 作为输入，输出每个作用点对应的升序 $k$ 元子集。一般识别用 $m\ge5$、$m+2>(k+1)^2$，有界度识别用 $m\ge8$、$3k\le m$。其它表只调用本表地址。

## 地址索引

| 主流程步骤 | 对应地址 |
| --- | --- |
| 一般的开启、继续和大商步骤 | `F[0]`、`F[1]`、`F[2]` |
| 轨道链、有限基础求解和新鲜相位构造 | `F[5]`、`F[7]`、`F[8]` |
| 取出当前本原商，以及小商/积/单因子的分派 | `F[1000001]` 和 `F[1000003]` 至 `F[1000004]` |
| 枚举本原商、处理积、正规化单交错因子 | `F[1000005]`、`F[1000009]`、`F[1000026]` |
| 行正规形、传递行终端 | `F[2000000]`、`F[2001000]` 及 `F[2100000]` 起的行表 |
| 聚合读入、局部证书、有序比较、准备子问题 | `F[3000001]` 至 `F[3000004]`，辅助地址从 `F[3001000]` 起 |
| 有界度的继续、商测试、局部证书与聚合 | `F[5000000]`、`F[5000004]`、`F[5000020]` |
| 图入口、分量匹配与源自同构 | `F[5000173]`、`F[5000211]`、`F[5000335]` |

| 当前表 | 地址 | 指令用途 |
| --- | --- | --- |
| F | 0–999999 | [基本操作、一般入口和一般图包装](tables/addresses-core.md) |
| F | 1000000–1999999 | [本原商、乘积作用与奇偶分支](tables/addresses-primitive-quotients.md) |
| F | 2000000–2999999 | [行、列与正规形终端](tables/addresses-rows.md) |
| F | 3000000–4999999 | [局部证书、配对、聚合和矩形](tables/addresses-aggregation.md) |
| F | 5000000–5000172 | [有界度递归](tables/addresses-degree.md) |
| F | 5000173–5000463 | [图入口与逐球扩张](tables/addresses-graph.md) |
| 群和矩阵子程序 | 按表名 | [群操作、Johnson 识别、Hermite 和 Smith 终端](tables/addresses-primitives.md) |
| Vector | 0–799999 | [向量稳定子](tables/addresses-vector-01.md) |
| Vector | 800000–1599999 | [向量稳定子](tables/addresses-vector-02.md) |
| Vector | 1600000–2399999 | [向量稳定子](tables/addresses-vector-03.md) |
| Vector | 2400000–3199999 | [向量稳定子](tables/addresses-vector-04.md) |
| Vector | 3200000–3999999 | [向量稳定子](tables/addresses-vector-05.md) |
| Vector | 4000000–4739999 | [向量稳定子](tables/addresses-vector-06.md) |

## 指令体索引

| 编号区间 | 子程序体 |
| --- | --- |
| T1–T354 | [逐条指令](tables/bodies-01.md) |
| T355–T816 | [逐条指令](tables/bodies-02.md) |
| T817–T1167 | [逐条指令](tables/bodies-03.md) |
| T1168–T1586 | [逐条指令](tables/bodies-04.md) |
| T1587–T1791 | [逐条指令](tables/bodies-05.md) |

[元组细化](refinement.md) · [正确性与复杂度](complexity.md) · [来源与许可证](NOTICE.md)
