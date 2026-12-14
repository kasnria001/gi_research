# 最后一条结构路线：模块、join、split 与轨道群的精确边界

## 0. 结论先行

这条路线能给出一个完全确定、可实现、可返回同构和自同构生成元的子算法，但条件是模块分解或 split 分解中的所有 prime 商（或 prime bag）都足够小。设

- `mw(G)` 是模块分解树中 prime 商的最大顶点数；
- `sw(G)` 是约化 split tree 中 prime bag 的最大 marker 数；
- `k` 是输入对的 `max(mw(G), mw(H), sw(G), sw(H))`。

对已知分解树，逐个 prime 商枚举至多 `q!` 个顶点双射并进行标签和边检查，得到确定的规范形、一个同构和完整自同构陪集。位时间为

\[
  (|V|+|E|)^{O(1)}\,\exp(O(k\log(k+1))).
\]

因此 `k log(k+1)=o((log n)^2)` 时，这条子算法达到 `exp(o((log n)^2))`；`k=O(log n/log log n)` 时为多项式时间。一般图没有这样的 `k` 上界。存在同时没有非平凡模块、没有可用 join 分解，并且保留线性大小 prime 残余的 CFI、primitive SRG、Johnson 和同步匹配实例。轨道划分和 Schreier–Sims 只在已经给出群生成元或一个已知 prime 商同构时工作，不能产生缺失的 prime 商同构。于是本路线没有得到一般图的 `exp(o((log n)^2))` 算法。

下文给出子算法的精确定义、正确性和边界。所有无法证明的覆盖性均保留为 `UNRESOLVED`。

---

## 1. 模块分解和 join/prime 递归

### 1.1 定义

`M subset V(G)` 是模块，如果每个 `x notin M` 对 `M` 中的顶点要么全部相邻，要么全部不相邻。单点和整个顶点集是平凡模块。强模块彼此不交或包含，构成唯一的模块分解树。对任一内部节点 `X`，取其最大真强子模块 `M_1,...,M_t`，得到商图 `Q_X`，其中 `i,j` 相邻当且仅当 `M_i,M_j` 之间是完全连接。

Gallai 分解定理给出三种节点类型。

- **parallel**：`Q_X` 是空图。等价地，`G[X]` 不连通。
- **series**：`Q_X` 是完全图。等价地，`\overline{G[X]}` 不连通。这就是 join 节点。
- **prime**：`Q_X` 没有非平凡模块。

当节点有两个孩子时，空商和完全商的表示有约定歧义，规范实现固定一种约定即可。颜色可以作为孩子标签，或者用固定大小的 marker gadget 编码成无色图。

模块分解可在线性或多项式时间构造。下面只使用它的唯一性和商图性质，不把分解算法当成 GI 黑盒。

### 1.2 精确规范形算法

定义 `CanonMD(X)`，输入模块树节点 `X`，返回一段规范字符串以及自同构群的强生成集。

```text
CanonMD(X):
    if X is a leaf v:
        return CodeLeaf(color(v)), Generators({id_v})

    for each child Y of X:
        (code[Y], gens[Y]) <- CanonMD(Y)

    if type(X) = parallel or series:
        sort the multiset of pairs (type(X), code[Y])
        code <- Encode(type(X), sorted multiset)
        gens <- LiftChildGenerators(gens[Y])
                plus adjacent transpositions of equal-code children
        return code, gens

    # prime node
    Q <- quotient graph on the children of X
    label each quotient vertex Y by code[Y]
    enumerate every label-preserving bijection f: V(Q) -> [t]
    reject f unless f preserves all quotient edges
    choose the lexicographically least Encode(Q^f, ordered child codes)
    collect all valid f and run Schreier-Sims on them
    lift each valid quotient map through the recursively obtained child maps
    return the selected code and lifted strong generators
```

为了比较两棵树，先比较根代码；在 parallel/series 节点按相同代码匹配孩子；在 prime 节点检查所有保持孩子标签的商图双射，再递归调用匹配的孩子。若没有有效双射则返回 `EMPTY`。保留全部有效商图双射、而不是只保留一个，得到完整的同构陪集。给定一个同构 `f` 和自同构强生成集 `A`, 返回陪集 `fA`。

正确性只用两点。

1. 强模块分解是唯一的，因此同构必须保持节点类型和子树集合。
2. 模块之间的邻接是完全或空，故在 prime 节点递归同构恰好等价于带子树标签的商图同构。

parallel/series 节点的对称性是等代码孩子的对称群和孩子自同构群的 wreath-product 提升。相邻换位和孩子生成元足以生成该群。prime 节点的完整商图自同构由枚举后交给 Schreier–Sims 压缩为强生成集；不假设群的阶有界。

### 1.3 复杂度

模块树的孩子边总数是 `O(n)`。若所有 prime 商大小 `q` 都不超过 `k`，每个 prime 节点花费 `q! poly(q)`，所以总时间至多

\[
  poly(n) + \sum_{P\ prime} q_P!\,poly(q_P)
  \le poly(n)\,k!.
\]

使用精确二进制整数和邻接位表，位复杂度仍为

\[
  \exp(O(k\log(k+1)+\log n)).
\]

这给出上面声明的有界 `mw` 子算法。特别地，cograph（只有 parallel/series 节点）得到确定多项式规范形，固定 modular-width 得到固定参数的多项式算法。`k=O(log n/log log n)` 时 `k! = n^{O(1)}`，而 `k log k=o((log n)^2)` 时达到目标次二次对数指数。

### 1.4 join 不能再缩小 prime 节点

先取连通分量和补图连通分量只是模块树最上面的 parallel/series 情形。若图和补图都连通，join 分解立刻停止。模块树中的 prime 根可以有 `t=n` 个单点孩子，此时商图就是输入图本身。任何声称“递归到 join 商即可”的证明都在这一步遗漏了 prime 情形。

---

## 2. Split decomposition 的精确子算法

### 2.1 Split 和 split tree

一个 split 是一个分割 `V=X\dot\cup Y`，跨分割的边可以写成一个完全二部块 `X_1\times Y_1`，其余跨边为空。标准约化 split tree 的内部 bag 是 star、clique 或 prime bag，marker 顶点表示相邻 bag 的接口。Cunningham 的 split decomposition 具有唯一的约化树。构造树、识别和规范化 star/clique bag 都是多项式时间，实际上有线性实现。

### 2.2 精确规范形

在约化 split tree 上执行与 `CanonMD` 同样的后序算法。

- star bag 固定中心 marker 后，对相同子树代码的叶臂排序。
- clique bag 对所有相同代码的 marker 做对称群提升。
- prime bag `P` 取其 marker 图和各 marker 的子树代码作为顶点标签，枚举标签保持的 `|P|!` 个双射，选字典序最小表示并用 Schreier–Sims 压缩全部自同构。

跨 bag 的 marker 方向按标准约化树规则处理。每个树边只被处理常数次，因此若所有 prime bag 大小至多 `k`，位时间同样是

\[
  poly(n)\exp(O(k\log(k+1))).
\]

没有 prime bag 的图是 distance-hereditary 分支，得到确定的多项式规范形。固定 split-width 也得到上面的有界参数算法。

### 2.3 为什么 split tree 不能覆盖一般图

prime bag 的大小没有一般上界。一个图可以同时是模块意义下的 prime 和 split 意义下的 prime，因而两棵树都只有一个线性大小残余。对高围长 CFI 选取 3-连通基图时，非平凡 split 会产生跨块 `K_{2,2}`，从而产生 4-圈，而 CFI 图可取围长大于 4；因此该 CFI 变体的约化 split tree 也只有线性 prime bag。对 primitive SRG，非退化 split 的四个块 `A=X_1,C=X\setminus X_1,B=Y_1,D=Y\setminus Y_1` 中的 `c\in C,d\in D` 没有共同邻点，和 `\mu>0` 矛盾；退化 split 是模块，已被 primitive 条件排除。所以这些 SRG 的 split tree 也没有可用分解。Johnson 图在 `k=2` 时属于 primitive SRG；一般 `k` 的模块根已经是线性 prime，split 细化即使产生 bag，也没有已证的次线性上界，不能用于一般性复杂度证明。

---

## 3. 轨道划分和置换群原语的确切作用

给定一个显式生成元集合 `S\subseteq Sym(\Omega)`，轨道可以用生成元和逆生成元的 BFS 在 `poly(|\Omega|,|S|)` 时间得到。Schreier–Sims 对给定生成元计算基、强生成集、阶、成员测试和点稳定子，也都是多项式位复杂度。它们不能凭空产生自同构生成元。

在一个 prime 节点 `Q`，需要的是

\[
 Iso(Q,Q')=\{f\in Sym(t):f\text{ 保持标签和边}\}.
\]

若已经找到一个 `f` 且已知 `Aut(Q)` 的生成元，Schreier–Sims 可以把结果压成完整陪集 `fAut(Q)`。但找到第一个 `f` 或生成 `Aut(Q)` 正是带颜色的 prime-quotient GI/GA 问题。对 `t` 个单点孩子，子树标签没有提供任何辅助信息，等价于原始 GI。

轨道划分也有两个相反而都不充分的极端。

- 顶点传递的 prime 图（例如 Johnson 和 primitive SRG）只有一个轨道，商没有缩小。
- 非对称 prime 图的自同构群是平凡群，轨道都是单点。给两个隐藏编号的同一非对称图，单点轨道仍不能找出两编号之间的同构。

所以“先求轨道再递归”只有在一个独立定理保证轨道划分严格压缩并保留全部关系时才是算法。该定理在一般 prime 残余上没有证明。

---

## 4. 四类必须通过的压力测试

### 4.1 CFI 图

取 3-正则连通基图 `B`，每个基顶点 `v` 有六个 edge vertices `e_{v,i}^0,e_{v,i}^1` 和四个偶子集 middle vertices `m_{v,S}`，其中

\[
N(m_{v,S})=\{e_{v,i}^{1_{i\in S}}:i\in\delta(v)\},
\]

每条基边再按 twist bit 把两个 edge vertex 配对。局部十点 incidence gadget 没有非平凡模块。可以直接检查四个 middle 邻接集

\[
\{000\},\ \{110\},\ \{101\},\ \{011\}
\]

在三个 edge-pair 上的 incidence。任意局部子集若含两个点，另一个局部点区分它们；局部 gadget 因而为 prime。若一个全图模块同时碰到 gadget `C_v` 和其外部，局部邻点表以及每个 edge vertex 只有一个跨 gadget 邻点，强迫它包含 `C_v`；而 `C_v` 中的任一 edge vertex 的跨边邻点只看见 `C_v` 的一个点，除非该邻点也被包含，否则模块条件立即失败。沿连通基图传播后，只可能得到单点或整个顶点集。因此标准连通 CFI 图可以取为模块意义下的 prime，twist 不改变这个结论。

CFI 的非同构扭转差异在跨 gadget 的循环空间奇偶中。模块树不会把它压成更小的商；即使已识别云并用 `GF(2)` 线性方程处理奇偶，这也只是一个额外的仿射分支，不能替代任意 prime 残余的覆盖定理。高围长基图还使 split tree 退化为一个线性 prime bag，如 §2.3 所述。

### 4.2 强正则图

对参数 `(v,d,lambda,mu)` 的 SRG，若图或补图不连通，分别是等大小团的并或完全多部图，parallel/series 模块分解可在多项式时间处理。若图和补图都连通（primitive SRG），标准模块计数引理给出

> primitive SRG 没有非平凡模块。

证明要点是把模块外部划成 `A`（完全邻接模块）和 `B`（完全不邻接模块）。令模块内度为 `s`。对 `x\in M,a\in A`，共同邻点数给出 `deg_A(a)=lambda-s`；对 `x\in M,b\in B`，共同邻点数给出 `deg_A(b)=mu`。在补图中交换 `A,B`，消去这些四个常数后得到 `mu=0` 或补图的 `mu'=0`。这正是图或补图不连通的两个 imprimitive 情形。故 primitive SRG 的模块根就是本身。非退化 split 同样被 `c\in C,d\in D` 无共同邻点与 `mu>0` 排除。

Shrikhande 图和 `4\times4` rook 图都具有 `(16,6,2,2)`，非同构而且是 primitive。它们的模块/split 树都在 16 个顶点处留下 prime 残余。参数、谱和轨道的一元摘要不能替代这个商图同构。

### 4.3 Johnson 图

`J(v,k)` 的顶点是 `k`-子集，两个顶点在交集大小 `k-1` 时相邻。对 `2\le k\le v-2`，除 `J(4,2)` 这一补图为三个边的特殊例外外，图是模块意义下的 prime。一个直接证明是取模块中两个不同的 `k`-集 `A,B`，写

\[
R=A\cap B,\quad P=A\setminus B,\quad Q=B\setminus A,\quad S=V\setminus(A\cup B).
\]

若 `|A\triangle B|=2r`，选择

\[
C=(A\setminus\{a\})\cup\{x\}
\]

其中 `a\in P` 且按 `S,Q` 选择 `x`，可使 `C` 与 `A` 相邻而与 `B` 不相邻；唯一失败情形是 `v=4,k=2,A\cap B=\varnothing`。把所有这样的区分点加入模块，沿单元素交换闭包得到全部 `k`-集。因此非平凡模块只出现在该小例外或 `k=1,v-1` 的完全图/空图情形。`J(v,2)` 还是 primitive SRG 的特例，故 split-prime。

Johnson 的自然自同构群 `Sym(v)` 在 `k`-集上顶点传递，轨道划分只有一个单元。更重要的是，prime 节点上的二元残余 `A(S,T)` 可以是任意关系，不能因已知 Johnson 坐标就把它替换成少量交集层参数。因而 Johnson 坐标恢复本身没有消除 prime 商同构。

### 4.4 同步匹配二部关系

令 `L={ell_i}`、`R={r_i}` 为两个颜色类，加入颜色为 sync 的匹配边 `ell_i r_i`，再按任意 `0/1` 矩阵 `A` 加入跨边 `ell_i r_j`。颜色和 sync 边都可用常数大小 marker gadget 编码为普通简单图。任何保持颜色和 sync 的同构都具有

\[
 ell_i\mapsto ell_{pi(i)},\qquad r_i\mapsto r_{pi(i)},
\]

并且恰好保持矩阵 `A`。故两个任意 `m` 点图的同构等价于相应同步匹配图的颜色保持同构。这是一个线性大小的精确 GI 编码。

取对称的随机矩阵 `A`，并要求增广行/列向量（把 sync 位并入对角位）两两不同且每行每列同时有足够的 0 和 1。按模块定义，任意同色顶点对都被对侧某个顶点区分；颜色模块不能混合两侧。因此几乎所有这类同步匹配实例都是颜色意义下的 prime，prime 商大小为 `2m`。另一方面，若 `A` 非对称图的邻接矩阵，整体自同构通常是平凡的，轨道均为单点，但两份隐藏编号的矩阵比较仍然是 GI。若 `A` 取高度对称矩阵，轨道又会合并成大单元；这两个极端都不能给出统一的轨道下降。

---

## 5. 失败命题和不可隐藏的缺口

若要把本路线升级为一般图的 `exp(o((log n)^2))` 算法，至少需要下面一个新定理。

1. **Prime-width 定理**：每个一般图存在可构造的模块/split 规范分解，使所有未解决 prime 商大小满足 `q log q=o((log n)^2)`。
2. **Prime-coset 定理**：给定任意带子树标签的 prime 商 `Q,Q'`，在 `exp(o((log n)^2))` 位时间内返回完整 `Iso(Q,Q')` 陪集，而不把该过程作为 GI 黑盒。
3. **轨道转移定理**：对任意 prime 残余，轨道/块系统严格缩小顶点域并保存全部二元关系，同时可构造等变的同构提升。

1 被 CFI、primitive SRG、Johnson 和同步匹配的线性 prime 残余直接否定为无条件结构命题。2 在 `Q` 的所有孩子都是单点、孩子标签相同的情形正是一般 GI。3 在 Johnson、CFI 和同步匹配上分别要求处理任意二元关系、全局奇偶和隐藏编号，当前没有证明。

因此正确的程序行为是：完成模块/split 树后，若 `k` 满足目标阈值，执行上述精确子算法；若遇到超阈值 prime 商，返回 `UNRESOLVED`（或明确调用现有准多项式 GI 过程并标注其 `exp(O((log n)^2))` 代价）。不能把 `PrimeGI`、`Aut(prime)`、轨道生成元或 Schreier–Sims 当作无需证明的 oracle。

---

## 6. 文献定位

模块分解使用 Gallai 的 canonical modular decomposition 以及 Habib–Paul 的算法综述；split tree 使用 Cunningham 的 split decomposition。置换群部分只使用标准 Schreier–Sims 和轨道 BFS。上述引用只支撑分解和群原语的已知多项式实现，不支撑一般 prime 商的次二次对数 GI 定理。

**最终状态：** 本报告给出精确的 `bounded modular-width/split-width` 子算法、复杂度和完整陪集提升，并在四类压力测试上定位线性 prime 残余。一般图的目标界仍未解决。
