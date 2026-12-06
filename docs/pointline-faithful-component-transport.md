# 多辛分量的忠实辅助图运输

本节给出多个真辛换位分量的**精确**辅助图编码。它修正了早期仅记录零/非零及有序点对辛轨道类型的粗粒度 profile 图：profile 图可以作为必要不变量和预筛选，但不能单独作为精确 transporter。

## 1. 为什么仅有轨道直方图不够

若只把每个分量上的向量投影替换成零/非零标记、把有序点对替换成六种辛轨道类型，再记录各类型的重数，就丢失了不同记录之间使用的是同一个分量向量这一事实。单独的有序点对轨道相等，不保证存在一个辛等距同时实现所有记录的对应。

例如在维数至少 $6$ 的辛空间中，可取三个线性无关且两两正交的非零向量 $a_1,a_2,a_3$，也可取两个线性无关的正交非零向量 $b_1,b_2$ 并令 $b_3=b_1+b_2$。两组三元组中任意两项都是不同、非零且正交，因此所有两两轨道类型完全相同；但前一组线性无关，后一组线性相关，不存在一个线性辛等距把前一有序三元组映到后一有序三元组。

因此，粗 profile 图只能用于快速拒绝或排序候选；要得到严格 transporter，必须让所有记录引用同一批实际分量向量节点，或使用等价的全局一致性约束。

## 2. 输入与分解

令 $A$ 为私有配点邻接矩阵，$N=2^k-1$。恢复
\[
E=\mathbb F_2^N/\ker A,\qquad
\beta([x],[y])=x^{\mathsf T}Ay,
\]
以及 PointLine 向量 $q\in\mathbb F_2^k$ 的隐藏地址 $\alpha(q)\in E$，约定 $\alpha(0)=0$。

从完整 unary/binary 表中认证真辛换位方向，建立方向图并选取完整非退化分量
\[
C_i=S_i\setminus\{0\},\qquad
S_i\perp S_j\ (i\ne j).
\]
令
\[
W=(S_1\perp\cdots\perp S_d)^\perp.
\]
每个地址唯一分解为
\[
\alpha(q)=a_1(q)+\cdots+a_d(q)+w(q),
\quad a_i(q)\in S_i,\ w(q)\in W.
\]
真辛换位生成元保证每个 $Sp(S_i)$ 都是原 PointLine 的真实线性自同构群。组件分解在任意 PointLine 同构下不变，因此可以在辅助图中匿名交换同维分量。

## 3. 忠实有色 incidence graph

所有节点角色使用不同颜色；所有边角色使用不同边颜色。若后端只接受简单有色图，将每条带色边替换为一枚带原边颜色的细分点。

1. **分量标记点** $C_i$：颜色记录 $s_i=\dim S_i$。
2. **分量向量点** $V_{i,a}$：对每个 $a\in S_i$（包括零向量）建点。零向量有单独颜色；若 $\beta(a,b)=1$，就在 $V_{i,a},V_{i,b}$ 间连一条 COMPONENT-FORM 边。每个 $V_{i,a}$ 连接到 $C_i$。
3. **剩余向量点** $Z_w$：对每个 $w\in W$ 建点，零向量有单独颜色；若 $\beta(w,w')=1$，连接一条 RESIDUAL-FORM 边。
4. **地址点** $P_q$：对每个 $q\in\mathbb F_2^k$ 建点，颜色记录完整 unary 值和 $q=0$ 标记。$P_q$ 连接到 $Z_{w(q)}$。
5. **地址槽点** $T_{q,i}$：对每个地址 $q$ 和每个分量 $i$ 建点，分别用 ADDRESS、COMPONENT、VALUE 三种边连接到 $P_q,C_i,V_{i,a_i(q)}$。这使每个地址在每个分量上的实际投影都被全局一致地引用。
6. **二元记录点** $B_{q,r}$：对每个有序对 $(q,r)$ 建点，颜色记录完整 binary/线颜色值；若 $q=0$、$r=0$ 或 $q=r$，使用不参与原表比较的统一哨兵值。分别用 LEFT、RIGHT 边连接到 $P_q,P_r$。
7. **加法记录点** $D_{q,r}$：对每个有序对 $(q,r)$ 建点，分别用 ADD-LEFT、ADD-RIGHT、ADD-SUM 边连接到 $P_q,P_r,P_{q+r}$。

地址点、二元记录点和加法记录点是关键：前者保留每个物理 PointLine 向量，二元记录点保留完整表，加法记录点保留整个向量空间的加法图。分量向量点则保证同一个分量辛等距必须同时搬运所有地址槽，而不能对每条记录独立选择一个局部等距。

## 4. 精确性定理

**定理。** 两个 PointLine 输入同构，当且仅当其忠实辅助有色图同构。并且源 PointLine 自同构群与辅助图自同构群自然同构；跨图 transporter 也一一对应。

**正向。** 任一 PointLine 同构给出向量空间线性双射 $f$，保持 unary、完整 binary 和加法。它还保持私有邻接矩阵诱导的辛形式，故共轭搬运全部真换位、方向图分量及其正交补。于是它在每个 $S_i$ 上诱导一个辛等距，在 $W$ 上诱导辛等距，并按 $q\mapsto f(q)$ 搬运地址点、槽点、二元记录点和加法记录点，得到辅助图同构。

**反向。** 辅助图同构必须把 ADDRESS 角色映到 ADDRESS 角色，故诱导一个双射 $f:\mathbb F_2^k\to\mathbb F_2^k$。零地址是唯一带零标记的地址点。加法记录点的三条带角色边强制
\[
f(q+r)=f(q)+f(r)
\quad\text{对所有 }q,r,
\]
所以 $f$ 是线性双射。地址点颜色保证 unary 值保持；二元记录点及其 LEFT/RIGHT 端点保证完整 binary/线颜色保持。故 $f$ 是 PointLine 同构，并可通过 `VertexMap` 唯一提升到原物理图。

**群。** 上述两个方向给出地址置换上的一一对应，因此
\[
\operatorname{Aut}(P)\cong\operatorname{Aut}(\mathcal F_P).
\]
这里不再声称粗 profile 图的自群是原群除以 $\prod_i Sp(S_i)$ 的商；真辛分量的作用由辅助图中的实际向量点忠实展示。

## 5. 规模与复杂度

令 $s_i=\dim S_i$，$r=\dim W$，则 $\sum_i s_i+r=k$，且 $d\le k/2$。有
\[
\sum_i2^{s_i}\le2^k=N+1,\qquad 2^r\le N+1.
\]
辅助图节点数为
\[
O\bigl((N+1)^2+d(N+1)+\sum_i2^{s_i}+2^r\bigr)=O(N^2).
\]
COMPONENT-FORM 与 RESIDUAL-FORM 边总数至多
\[
\sum_i4^{s_i}+4^r\le 4^k=O(N^2).
\]
地址槽边为 $O(dN)$；二元记录边为 $O(N^2)$；加法记录边为 $O(N^2)$。因此
\[
|V(\mathcal F_P)|=O(N^2),\qquad
|E(\mathcal F_P)|=O(N^2).
\]
PointLine 物理图阶 $n=\Theta(N^2)$，所以辅助图点数和边数均为 $O(n)$。精确 transporter 的费用为
\[
\operatorname{poly}(n)+T_{\rm GI}(O(n),O(n)),
\]
其中 $T_{\rm GI}$ 是一次有色图同构、见证及自群生成元的费用。该编码不枚举 $\prod_\rho d_\rho!$，但它本身并不把一般 GI 后端变成多项式；若后端仍使用准多项式 GI，整体仍是准多项式上界。

粗 profile 的局限也有独立回归：在六维辛空间中，三个独立的两两正交向量与 $(b_1,b_2,b_1+b_2)$ 的每一对都具有同一 pair-orbit 类型 4，但两组三元组的线性秩分别为 3 和 2。脚本验证这一反例，避免把局部轨道类型误当成全局一致运输。

## 6. 参考实现与回归

`experiments/pointline_sparse_basis.py` 中的 `build_faithful_component_auxiliary_structure` 构造上述图；`colored_auxiliary_isomorphism` 是一个有界精确 individualization-refinement 参考后端，可在小实例上枚举全部同构和自同构。当前它不是可扩展的生产 GI 引擎。

$k=4$、两个二维辛分量的测试得到 $571$ 个节点和 $1406$ 条边。带有序线颜色时，源自群和跨图 transporter 都有 $36=|Sp(2,2)|^2$ 个元素；把两个线颜色槽对称化后，自群阶变成 $72=36\cdot2$，对应两个分量的匿名交换。每个返回的辅助图同构都逐一核验地址加法和完整 binary 表。
