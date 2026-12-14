# 第七阶段：群作用二分的统一障碍

## 目标

本报告尝试把前六阶段的障碍统一到一个群作用二分，并寻找如下算法。

```text
DichotomyCoset(G, H):
    encode graph isomorphism as StringCoset(K, x, y)
    compute a permutation-group section of K
    if the section has a short base:
        enumerate base images and lift exact cosets
    else:
        use primitive/product/diagonal classification
        batch the residual relation on the large section
```

目标是让短基分支耗时

\[
\exp\!\left(o((\log n)^2)\right)
\]

并让大基分支拥有同样的完整陪集界。报告给出短基程序和条件性大基接口，随后证明自然 `Sym(m)` 在二元子集上的关系轨道已经包含一般图同构。因此仅靠群作用分类无法闭合目标。

## 1. 字符串陪集模型

令 `K≤Sym(Ω)` 由显式生成元给出，令 `x,y:Ω→Σ` 是有限字母表字符串。定义

\[
\operatorname{Coset}(K;x,y)=\{g\in K:x(g^{-1}\omega)=y(\omega)\text{ 对所有 }\omega\in\Omega\}.
\]

返回值要求是空集，或一个代表与源稳定子生成元，表示完整左陪集。图同构可以用顶点颜色、边颜色和成对位置编码为这个模型。完整陪集是必要的，因为上层递归需要核、目标扭曲和后继群的提升。

定义 `Base(K)` 为最小点基大小。一个有序点集 `b=(b_1,...,b_r)` 是基，当且仅当 `K_(b)=1`。这里的点基只针对环境群 `K`，并不等于字符串稳定子

\[
K_x=\{g\in K:x^g=x\}.
\]

后者的计算本身就是字符串同构问题。

## 2. 短基分支的完整伪代码

假设输入已经给出一个环境群 `K` 的生成元以及一个长度至多 `k` 的基 `b`。`Transporter` 使用 Schreier–Sims 的基链和强生成集，返回满足 `g(b_i)=c_i` 的唯一群元素，或返回空集。

```text
ShortBaseCoset(K, x, y, b, k):
    r <- length(b)
    if r > k:
        return UNKNOWN
    H <- PointwiseStabilizer(K, b)
    if H is not the identity group:
        return UNKNOWN

    answer <- EMPTY_COSSET_UNION
    for every ordered r-tuple c of distinct elements of Omega:
        g <- Transporter(K, b, c)
        if g = NONE:
            continue
        if for every omega in Omega:
               x(omega) = y(g(omega)):
            add g and the identity stabilizer to answer
    return ReduceCoset(answer)
```

### 正确性

若 `g` 是真实字符串同构，则 `c=g(b)` 是枚举中的一个元组，`Transporter` 返回同一个 `g`。因此真实同构不会遗漏。若程序加入 `g`，逐位置检查已经证明 `x^g=y`。由于 `b` 是基，任意给定的 `c` 至多对应一个 `g`，所有通过检查的元素正好是目标陪集。`ReduceCoset` 只合并相对排列属于源稳定子的代表，因此不会丢失核。

### 复杂度

令 `N=|Ω|`，取

\[
k=\left\lceil\frac{\log(N+2)}{\log\log(N+3)}\right\rceil.
\]

枚举数至多为

\[
N^k=\exp\!\left(O\!\left(\frac{(\log N)^2}{\log\log N}\right)\right).
\]

强生成集、成员测试和每次字符串验证都是输入大小的多项式。因此已知短基时，这个分支达到严格的 `exp(o((log N)^2))` 位时间。

## 3. 大基条件性接口

对没有短基的实例，定义以下接口。

```text
LargeSectionTransfer(K, x, y, SectionData):
    # SectionData records primitive, product, or diagonal coordinates.
    identify the non-abelian socle and its exact action
    construct a compressed residual certificate C(x,y,SectionData)
    return every residual coset and all kernel lifts
```

若该接口对所有 primitive、product 和 diagonal sections 在

\[
\exp\!\left(o((\log N)^2)\right)
\]

位时间内返回完整陪集，则 `DichotomyCoset` 的大基分支也满足目标。正确性要求 `C` 分离所有非同构残余，且输出的核提升与原环境群的作用严格相容。只返回一个代表或一个必要条件不足以接入父级递归。

## 4. 精确大基反例

令 `V=[m]`，令

\[
\Omega_2=\binom{[m]}2,
\qquad K=\operatorname{Sym}(m)
\]

以自然方式作用于二元子集。给定任意简单图 `X`，定义一元字符串

\[
x_X(\{i,j\})=1
\quad\Longleftrightarrow\quad
\{i,j\}\in E(X).
\]

则对任意 `X,Y`

\[
X\cong Y
\quad\Longleftrightarrow\quad
x_X,x_Y\text{ 在 }K\text{ 下同轨道}.
\]

若 `B` 是 `K` 在 `\Omega_2` 上的点基，令 `U` 为所有基中二元子集的并。若 `|[m]\setminus U|≥2`，交换两个未出现的原子会逐点固定 `B`，所以

\[
|B|\ge \left\lceil\frac{m-1}{2}\right\rceil.
\]

因此这是一个大基实例，而其字符串陪集问题恰好是一般图同构。这个反例不证明复杂度下界，它证明任何“大基即易解”的无条件引理都已经包含用户要求的核心算法。

## 5. 产品和对角作用的反例

令 `L={l_i}` 和 `R={r_i}` 是两个颜色副本，环境群为同一个 `Sym(m)` 在两侧同步作用。加入同步匹配 `l_i r_i`，并把任意图 `X` 的边编码成跨边 `l_i r_j` 和 `l_j r_i`。同步匹配强制同一个置换作用在两侧，因而

\[
B_X\cong B_Y\quad\Longleftrightarrow\quad X\cong Y.
\]

这说明产品或对角坐标分解不能仅凭局部矩阵签名完成大基转移。完整跨关系必须被保留，保留后问题仍然是一般图同构。

## 6. 为什么关系稳定子不能先求出来

有时会把 `K_x` 的基大小当作大基二分的第二参数。对 `K=Sym(V)` 和 `x` 为图的边字符串，有

\[
K_x=\operatorname{Aut}(X).
\]

在刚性图上 `K_x` 是平凡群，在强正则图上它可能很大。可是从生成元 `Sym(V)` 和字符串 `x` 计算 `K_x` 的完整生成元正是图自同构问题。先求 `K_x` 再应用小基算法会把原问题作为隐藏子程序。

## 7. 压力测试

- **CFI。** 已识别的二元云核可以进入 `GF(2)` 上的线性上同调分支。没有云坐标时，自动识别模块和验证所有未分离分支仍需新的全局定理。这里仅使用 CFI 对击穿有界支持证书，不声称排除任意秩逻辑。
- **强正则图。** Shrikhande 图和 `4×4` 车图共享参数 `(16,6,2,2)`。低阶轨道、谱和邻接代数不能自动给出大基转移。
- **Johnson 图。** `t=2` 的一元边字符串已经精确编码一般 GI。`t>2` 时二元残余 `A(S,T)` 的自然关系阶数为 `2t`，平衡关联编码没有严格降低活动域。
- **大自同构图。** `H_X=X\sqcup K_r` 保持 `H_X\cong H_Y` 当且仅当 `X\cong Y`，同时引入任意大的 `Sym(r)` 因子。群阶本身不能作为易解证书。

## 8. 条件性二分定理

若存在一个确定性程序，对任意字符串陪集实例完成以下两项之一，便可把短基分支接入一般 GI。

1. 输出长度至多 `k=O(log N/log log N)` 的等变基，并返回该基稳定子的完整陪集。
2. 在没有短基时，实现 `LargeSectionTransfer`，覆盖所有非阿贝尔 primitive、product 和 diagonal sections，并在目标位时间内返回完整陪集。

证明是短基枚举的第 2 节正确性和复杂度，加上大基接口的定义。第 4、5、6 节证明这两个条件不能由普通基分类、群阶、局部轨道或有限谱签名自动推出。

## 结论

群作用分类能把当前障碍命名为“非阿贝尔关系稳定子的全局 transfer”。它提供了一个完整的短基算法和严格的条件性大基接口。自然 `Sym(m)` 在二元子集上的一元关系、同步匹配产品作用以及带巨大 clique 的图族共同说明，绕过既有障碍需要真正的新型大基批处理定理。当前报告没有把该条件性接口写成已经完成的算法。
