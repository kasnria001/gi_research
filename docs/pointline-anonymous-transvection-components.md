# 多个完整辛分量的匿名联合运输

本节把 `gi_algorithm/docs/true-symplectic-transvections.md` 中的“匿名分量辅助图”思想专门化到 PointLine。与逐个枚举同型分量的 $d!$ 种配对不同，我们把各分量的共同辛群取商，并将所有剩余数据编码成一张有色辅助图；一次辅助图同构同时恢复分量排列、剩余正交补映射及全部表值。

当前实现入口只接受初始 `cases=[[]]`，且所有被剥离分量都必须是**完整非退化分量**。更一般的 Johnson/二次型方向图分量尚未接入。

## 1. 被剥离的群

设从实际私有邻接恢复了非退化交替空间
\[
E=\mathbb F_2^N/\ker A,\qquad
\beta([x],[y])=x^{\mathsf T}Ay,
\]
以及全部 PointLine 非零向量地址。对每个辛方向 $u\ne0$，其辛换位为
\[
\tau_u(x)=x+\beta(x,u)u.
\]
只保留同时满足 PointLine 加法、完整 unary 值和完整 binary/线颜色表的真方向。方向图在真方向间按 $\beta(u,v)=1$ 连边。

取所有完整非退化分量
\[
C_i=S_i\setminus\{0\},\qquad
\beta|_{S_i}\text{ 非退化}.
\]
不同 $S_i$ 两两正交。若 $s_i=\dim S_i$，则 $s_i$ 为正偶数，且
\[
E=S_1\perp\cdots\perp S_d\perp W,
\qquad W=(S_1+\cdots+S_d)^\perp.
\]
由辛换位生成定理，
\[
K=\prod_{i=1}^d K_i,qquad K_i=\operatorname{Sp}(S_i)
\]
是 PointLine 真实自同构群的子群，各因子可独立作用并在其他正交分量上恒等。特别地 $d\le k/2$。

对任意 $S_i$，$\operatorname{Sp}(S_i)$ 在非零向量上传递；在有序向量对 $(a,b)$ 上的轨道恰由以下六种类型决定：
\[
\begin{array}{c|l}
0 &(a,b)=(0,0)\\
1 &a=0,\ b\ne0\\
2 &a\ne0,\ b=0\\
3 &a=b\ne0\\
4 &a,b\ne0,\ a\ne b,\ \beta(a,b)=0\\
5 &\beta(a,b)=1.
\end{array}
\]
第 4 类在二维辛空间中不存在。此轨道分类是辛版 Witt 引理的直接结果。

## 2. 把每个地址分解为分量投影

对每个地址 $x\in E$，唯一写成
\[
x=a_1+\cdots+a_d+w,
\quad a_i\in S_i,\quad w\in W.
\]
因为每个 $S_i$ 非退化，投影可通过 Gram 矩阵求解；所有 $w$ 可由 $W$ 的一组基显式枚举。这里包括零地址 $x=0$，以便把表的对角和哨兵值统一编码。

对单地址定义匿名轨道键
\[
\kappa_1(x)=\bigl(w,\epsilon_1,\ldots,\epsilon_d\bigr),
\qquad \epsilon_i=\mathbf1[a_i\ne0].
\]
对有序地址对 $(x,y)$，令其分解为 $(a_i,w)$ 和 $(b_i,w')$，定义
\[
\kappa_2(x,y)=\bigl(w,w',\theta_1,\ldots,\theta_d\bigr),
\]
其中 $\theta_i$ 是 $(a_i,b_i)$ 的上述六类辛轨道编号。

由于 $K$ 是真实 PointLine 自同构群，unary 值在每个 $\kappa_1$ 轨道上恒定，完整 binary 记录（私有边位和线颜色）在每个 $\kappa_2$ 轨道上恒定。构造时仍逐项检查这一点；若同一键出现不同值，快速路径返回 `NOT_APPLICABLE`，绝不猜测。

## 3. 匿名分量辅助有色图

辅助图由四种角色组成。

1. **分量标记点** $C_i$：颜色为 $s_i$。同维分量因此可由图同构匿名交换。
2. **剩余空间点** $Z_w$：对每个 $w\in W$ 建一个点，零向量有单独颜色；若 $\beta_W(w,w')=1$，就在 $Z_w,Z_{w'}$ 间连一条指定颜色的边。这张子图完整展示 $W$ 的辛配对。
3. **一元记录点** $U_\kappa$：对每个实际出现的键 $\kappa_1=(w,\epsilon)$ 建一个点，颜色记录 unary 值及该轨道的重数；连接到 $Z_w$，并对每个 $i$ 连接到 $C_i$，边颜色记录 $\epsilon_i$。
4. **二元记录点** $P_\kappa$：对每个实际出现的有序键 $\kappa_2=(w,w',\theta)$ 建一个点，颜色记录完整 binary 值及该轨道的有序对重数。若 $w\ne w'$，直接以不同边颜色分别连接到 $Z_w,Z_{w'}$（LEFT/RIGHT）；若 $w=w'$，只连一次并使用 BOTH 边颜色。再把 $P_\kappa$ 连接到每个 $C_i$，边颜色记录 $\theta_i$。

所有节点角色、节点颜色和边颜色在源、目标两侧联合编码。可直接使用有色边图；若后端只接受普通有色简单图，则对每种带颜色的边建立一个细分点，并用其颜色保存原边颜色。LEFT、RIGHT、BOTH 是不同边颜色，因此即使 $w=w'$ 也不需要平行边或额外端点节点。

辅助图不枚举分量排列。一个有色图同构会同时给出：
- 分量标记点的置换；
- $W$ 的全部向量点置换；
- 对所有 unary 与 binary 轨道记录的一致搬运。

**辅助规模。** $d\le k/2$，且 $N=2^k-1$。一元记录点至多 $N+1$ 个，二元记录点至多 $(N+1)^2$ 个，剩余空间点至多 $N+1$ 个，分量标记点至多 $k/2$ 个；每个二元记录最多连接 $d+4$ 条边。因此
\[
|V(\mathcal A)|=O(N^2),\qquad
|E(\mathcal A)|=O(dN^2)=O(N^2\log N).
\]
PointLine 物理图阶 $n=\Theta(N^2)$，故辅助图有 $O(n)$ 个点、$O(n\log n)$ 条边。若用细分点编码边色，点数为 $O(n\log n)$。

## 4. 正确性与完整群

**原图同构必诱导辅助图同构。** 任一 PointLine 同构保持私有邻接矩阵，故诱导 $E$ 上的辛等距。它共轭搬运真辛换位，因而搬运完整非退化方向分量 $S_i$，并诱导一个分量置换及 $W$ 上的辛等距。辛等距保持每个分量的六类有序对轨道；原图同构又保持 unary 和完整 binary 值，所以所有一元、二元记录点及其重数都被搬运。

**辅助图同构必提升为原图同构。** 反过来，设辅助图同构给出分量置换 $\sigma$，并给出 $W$ 的向量置换 $h_W$。因为辅助图显式包含 $W$ 的全部向量及 $\beta_W=1$ 关系，$h_W$ 保持辛配对；非退化性和向量张满性保证它唯一延为线性辛等距。对每个 $i$，任选一份辛等距
\[
h_i:S_i\to S'_{\sigma(i)}.
\]
定义正交直和映射
\[
F=h_1\perp\cdots\perp h_d\perp h_W.
\]
任意单地址的匿名键被送到辅助图对应的一元记录，故 unary 值保持。任意有序地址对的六类分量轨道和 $W$ 端点被送到对应二元记录，故完整 binary 值保持。$F$ 本身是线性映射，所以也保持 $q+r$ 和全部三点线。由 `VertexMap` 唯一回填根、线、点和私有配点，得到物理图同构。

因此辅助图同构与原 PointLine 同构完全等价，不存在仅靠维数匹配而忽略线颜色或跨分量关系的问题。

令
\[
K=\prod_i\operatorname{Sp}(S_i).
\]
$K$ 的每个元素只改变各分量中的向量代表，不改变单向量零/非零状态或有序对的六类辛轨道，故它逐点固定辅助图。反过来，若原 PointLine 自同构在辅助图上作用平凡，则它固定 $W$，固定每个分量标记，并在每个 $S_i$ 上保持辛配对；所以它恰为独立的 $\operatorname{Sp}(S_i)$ 元素。于是有精确列
\[
1\longrightarrow K\longrightarrow
\operatorname{Aut}(P)\longrightarrow
\operatorname{Aut}(\mathcal A_P)\longrightarrow1.
\]
特别地
\[
|\operatorname{Aut}(P)|
=\left(\prod_i|\operatorname{Sp}(s_i,2)|\right)
 |\operatorname{Aut}(\mathcal A_P)|.
\]
跨图同构集合也有相同的 $|K|$ 倍数关系。

## 5. 见证、生成元和计费

调用一次完整的有色图运输子程序
\[
[\varphi,\operatorname{Gen}(\operatorname{Aut}(\mathcal A_P))]
=\operatorname{ColoredGraphTransport}(\mathcal A_P,\mathcal A_Q).
\]
若无辅助图同构，则原 PointLine 图不同构。否则：

- 从 $\varphi$ 读出分量置换 $\sigma$ 和 $W$ 向量映射 $h_W$；
- 对每个 $i$，用辛 Gram--Schmidt 任取 $h_i:S_i\to S'_{\sigma(i)}$；
- 令 $F=\perp_i h_i\perp h_W$，回填一份物理代表；
- 将所有真换位 $\tau_u$（$u\in C_i$）作为 $K$ 的生成元；
- 对每个辅助自群生成元，按其分量置换和 $W$ 映射任取相应的 $h_i$，构造并回填一个原图自同构；
- 将这些提升元与 $K$ 的生成元合并并约化，得到完整源自群。

这是完整群而不只是一个代表：辅助群生成商 $\operatorname{Aut}(P)/K$，而真换位生成核 $K$。任意跨图同构都由代表右乘源自群得到。

每个 $S_i$ 的群阶为
\[
|\operatorname{Sp}(2m_i,2)|
=2^{m_i^2}\prod_{j=1}^{m_i}(2^{2j}-1),
\qquad s_i=2m_i.
\]
因此原图自群阶和跨图见证数都可由辅助图群阶乘以 $|K|$ 得到。

构造辅助图费用为 $O(dN^2)$，即 $O(N^2\log N)$；生成真换位、投影、轨道键及物理回填均为多项式。总费用为
\[
\operatorname{poly}(n)+T_{\rm GI}(O(n),O(n\log n)),
\]
其中 $T_{\rm GI}(v,e)$ 是一次有色辅助图同构、见证和自群生成元的费用。**这里消除的是显式 $\prod d_\rho!$ 分量排列因子，不是声称一般 GI 子程序已变成多项式。**

## 实现状态

参考脚本已实现：从邻接恢复隐藏辛地址、识别完整非退化分量、构造一元/二元轨道记录、生成带类型的辅助 incidence graph，并对给定的已知点运输验证其诱导的辅助图节点映射。它还验证了分量置换、轨道记录值、边颜色、核群阶及完整 binary 表。

参考脚本现在还包含一个有界的精确 individualization-refinement（个体化—细化）有色多重图同构器。它在小实例上枚举全部辅助图同构，并可核对辅助自群阶；本回归实例的源自同构数和跨图同构数均为 1。**尚未实现的是可扩展的生产级 `ColoredGraphTransport` 后端及其一般自群生成元算法。** 该参考 IR 搜索在一般图上仍可能指数回溯，且目前只作为有限规模的正确性核验，不能替代通用 GI 引擎。主流程中的 `ColoredGraphTransport` 仍是理论接口，尚未完成生产级端到端集成。

## 6. 回归测试

参考脚本取 $k=6$，将空间分成三个二维正交辛分量。私有边位为三个辛配对之和，线颜色记录三个分量配对的元组。真方向图自动识别出三个分量，每个含三个方向，独立生成群阶为
\[
|\operatorname{Sp}(2,2)|^3=6^3=216.
\]
目标把线颜色元组的前两个分量交换；已知点运输因此交换两个匿名分量。辅助记录压缩为 $125$ 个二元轨道记录、$137$ 个节点和 $532$ 条边。参考 IR 枚举到唯一跨图辅助同构，源辅助自群也只有恒等元，成功恢复一个分量换位；若使用只记录第一个分量配对的非对称线颜色，同一换位会被辅助结构拒绝，而恒等运输仍通过。

可运行 `python3 experiments/pointline_sparse_basis.py` 重现。该测试验证多分量匿名编码、精确辅助图同构、商自群阶和完整核群的有限实例，不替代通用辅助图 GI 子程序的最坏时间分析。
