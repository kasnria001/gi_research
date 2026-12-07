# 当前完整 PointLine 伪代码的 \(n^{\Omega(\log\log n)}\) 下界

> **结论范围。** 对当前 SolvePointLine 的既定控制流，可以证明存在输入族使其最坏运行时间至少为 \(n^{\Omega(\log\log n)}\)。下界来自 **Bliss 之前必经的 CosetBlockSignatureTransport**，不依赖 Bliss 的最坏情况，也不是对 PointLine 同构问题本身的复杂度下界。若修改控制流或用群压缩替换该递归搜索，必须重新分析。

## 1. 构造

令 \(k=2t\)，并取一个 \(t\) 维空间 \(U\) 及其对偶空间 \(U^*\)。写
\[
V=U\oplus U^*,\qquad
\omega((u,\xi),(v,\eta))=\xi(v)+\eta(u).
\]
于是 \(U\) 是一个 Lagrangian 子空间：\(\omega|_U=0\) 且 \(U^\perp=U\)。

令 \(\sigma:U^*\to U^*\) 是一个固定零向量的置换。定义
\[
\pi(u,\xi)=(u,\sigma(\xi)).
\]
因此 \(\pi\) 逐点固定 \(U=U\oplus\{0\}\)，并把每个纤维 \(U\times\{\xi\}\) 映射到另一个纤维 \(U\times\{\sigma(\xi)\}\)，但一般不是 \(V\) 上的线性映射。

在 \(V\setminus\{0\}\) 上定义私有二元关系图
\[
q\sim_\pi r
\quad\Longleftrightarrow\quad
\omega(\pi(q),\pi(r))=1.
\]
PointLine 物理图使用标准加法线
\[
\{q,r,q+r\}
\]
以及该私有图作为 private binary table；所有 unary 值和 line colors 取常数。令
\[
N=2^k-1,\qquad
n_k=1+\frac{N(N-1)}6+2N
=\Theta(N^2)=\Theta(4^k).
\]

关键是选择 \(\sigma\)，使其破坏所有非平凡商空间平移的共轭关系。

## 2. 存在没有平移共轭的 \(\sigma\)

对 \(b\in U^*\)，记
\[
T_b(\xi)=\xi+b.
\]
我们需要
\[
\boxed{\quad
\sigma^{-1}T_b\sigma\ne T_c
\quad\text{对所有 }b,c\in U^*\setminus\{0\}.
\quad} \tag{1}
\]

这样的 \(\sigma\) 对充分大的 \(t\) 必然存在。证明如下。令 \(m=|U^*|=2^t\)，从所有固定 \(0\) 的置换中均匀随机选取 \(\sigma\)，总数为 \((m-1)!\)。

固定非零 \(b,c\)。方程
\[
\sigma^{-1}T_b\sigma=T_c
\]
有解：取一个线性可逆映射把 \(c\) 送到 \(b\) 即可。所有解构成一个陪集，其大小等于 \(T_b\) 的中心化子中固定 \(0\) 的元素数。由于 \(T_b\) 是 \(m/2\) 个不相交二循环，该数量为
\[
2^{m/2-1}(m/2-1)!.
\]
因此由并集界，
\[
\Pr[\exists b,c\ne0:\sigma^{-1}T_b\sigma=T_c]
\le
(m-1)^2\,
\frac{2^{m/2-1}(m/2-1)!}{(m-1)!}
=\exp(-\Omega(m\log m)).
\]
该概率趋于零，故满足 (1) 的 \(\sigma\) 存在。

## 3. 所有真正的辛换位方向都落在 \(U\) 中

对 \(w=(a,b)\in U\oplus U^*\)，定义隐藏辛换位
\[
\tau_w(z)=z+\omega(z,w)w,
\]
以及它在 PointLine 地址坐标上的共轭置换
\[
\phi_w=\pi^{-1}\tau_w\pi.
\]

若输入地址为 \((u,\xi)\)，记
\[
c=\langle\sigma(\xi),a\rangle+\langle b,u\rangle.
\]
直接计算得到
\[
\phi_w(u,\xi)
=
\left(
u+ca,\;
\sigma^{-1}(\sigma(\xi)+cb)
\right). \tag{2}
\]

现在假设 \(b\ne0\)。取 \(u_0\in U\) 使得 \(\langle b,u_0\rangle=1\)。将 \(u\) 替换为 \(u+u_0\)，式 (2) 中的 \(c\) 恰好翻转。于是第二坐标的差为
\[
\sigma^{-1}(\sigma(\xi)+b)+\xi,
\]
它必须在所有 \(\xi\) 上恒定，才能是某个线性映射对固定向量 \((u_0,0)\) 的像。换言之，若 \(\phi_w\) 线性，则 \(\sigma^{-1}T_b\sigma\) 必须是某个平移 \(T_c\)，与 (1) 矛盾。

所以
\[
\phi_w\text{ 线性}\quad\Longrightarrow\quad w\in U. \tag{3}
\]

对 \(w=(a,0)\in U\)，式 (2) 化为
\[
\phi_w(u,\xi)
=
\left(u+\langle\sigma(\xi),a\rangle a,\xi\right).
\]
这些方向可能有一部分通过加法测试，但由 (3)，所有真正方向都包含在各向同性空间 \(U\) 中。因此任意两个真正方向的辛配对均为零；方向图的连通分量只能是孤立点，其张成空间是一维退化空间。

这给出两个控制流结论：

- PartialSymplecticComponentTransport 只接受完整非退化真辛换位分量，因此在此族上返回 NOT_APPLICABLE。
- FullSymplecticTransvectionTransport 检查所有非零方向；任意 \(b\ne0\) 的方向都不能通过加法测试，因此它也返回 NOT_APPLICABLE。

## 4. 签名分支之前没有其他快捷路径返回

令 \(H_0\) 为标准辛图：顶点是 \(V\setminus\{0\}\)，边条件为 \(\omega(q,r)=1\)。上面的私有图 \(H_\pi\) 是 \(H_0\) 的置换副本。

有
\[
\operatorname{Aut}(H_0)=\operatorname{Sp}(V,\omega).
\]
简证：图自同构保持所有非零点对的 \(\omega\) 值。将其在零向量上扩展为固定零点的映射 \(f\)，则对任意 \(x,y,z\)，
\[
\omega(f(x+y),f(z))
=\omega(x+y,z)
=\omega(f(x)+f(y),f(z)).
\]
由 \(\omega\) 非退化及 \(f\) 满射，得到 \(f(x+y)=f(x)+f(y)\)，故 \(f\) 线性且辛。于是
\[
\operatorname{Aut}(H_\pi)=\pi^{-1}\operatorname{Sp}(V,\omega)\pi.
\]

当 \(t\ge2\) 时，
\[
|\operatorname{GL}(2t,2)|
=2^{4t^2+O(1)}
>
2^{2t^2+t+O(1)}
=|\operatorname{Sp}(2t,2)|.
\]
因此，PairedBases 在 \(a=0\) 时使用的整组 \(\operatorname{GL}(k,2)\) 初等生成元不可能全部保持 source binary table；其“所有生成元均保持表格则直接返回”的快捷检查不会触发。

此外：

- 所有 unary 值及 line colors 恒定，没有非零地址的 singleton color bucket，故没有预先固定的非零基像；
- \(H_\pi\) 是标准辛图的置换副本，具有统一的大度数，不属于单边或小环的特殊入口；
- \(a=0\) 时每个基向量的 ColumnLists 至少包含全部 \(N\) 个目标地址，故 pending paired-basis case 非空。

结合上一节，两个辛换位终端均安全回退。因此，当前控制流必然到达 CosetBlockSignatureTransport，且存在一个 \(a=0\) 的 pending case。

## 5. 子空间—陪集签名在该族上无法剪枝

任取 \(A\in\operatorname{GL}(U)\)，定义辛映射
\[
g_A(u,\xi)=(Au,A^{-\mathsf T}\xi)
\]
以及私有关系图自同构
\[
\phi_A=\pi^{-1}g_A\pi.
\]
由于 \(\pi(u,\xi)=(u,\sigma(\xi))\)，
\[
\phi_A(u,\xi)
=
\left(Au,\;\sigma^{-1}(A^{-\mathsf T}\sigma(\xi))\right). \tag{4}
\]

设 \(W\le U\)，并令 \(f=A|_W\)、\(W'=A(W)\)。对任意 \(d=(u,\xi)\) 和 \(q\in W\)，式 (4) 给出
\[
\phi_A(d+q)=\phi_A(d)+f(q). \tag{5}
\]
所以 \(\phi_A\) 不仅保持 private binary table 和所有由其导出的 2-WL 稳定颜色，还把每个仿射块
\[
d+W
\]
映射为
\[
\phi_A(d)+W'.
\]
块内按 \(q\in W\) 排列的 unary、cross-binary 和 inner-binary 数据也逐项对应。于是完整块签名满足
\[
\Sigma_P(W,d)
=
\Sigma_P(W',\phi_A(d);f).
\]
又因为 \(\phi_A\) 是双射，它给出所有 \(d\notin W\) 与所有目标块代表 \(y\notin W'\) 的双射，因此全体补空间块签名的 histogram 也完全相同。

现在令源侧前 \(t\) 个基向量为 \(e_1,\ldots,e_t\)，并使它们张成 \(U\)。这可通过输入地址的基顺序实现。记
\[
W_j=\langle e_1,\ldots,e_j\rangle\le U.
\]
考虑任意深度 \(j<t\) 的部分映射 \(f:W_j\to W'_j\)，其中 \(W'_j\le U\)。对下一源基向量 \(d=e_{j+1}\)，任取
\[
y\in U\setminus W'_j.
\]
由于 \(f\) 是线性同构，且 \(d,y\) 分别不在源、目标子空间中，可以把 \(f\) 延拓为某个 \(A'\in\operatorname{GL}(U)\)，使 \(A'(d)=y\)。由式 (4)–(5)，该 \(A'\) 诱导的私有关系图自同构保持完整块签名，并把 \(d\) 送到 \(y\)。因此 **每一个** \(y\in U\setminus W'_j\) 都通过签名检查。

所以签名递归树在深度 \(t\) 至少有
\[
\prod_{j=0}^{t-1}(2^t-2^j)
=
|\operatorname{GL}(t,2)|
=
2^{t^2+O(1)} \tag{6}
\]
个节点。

## 6. 预算比较推出完整算法下界

当前签名分支的全局节点预算为
\[
B_k=N^{a_0+2},\qquad
a_0=\lceil\log_2(4k+1)\rceil.
\]
由于 \(k=2t\)，
\[
\log_2|\operatorname{GL}(t,2)|
=t^2+O(1)=\frac{k^2}{4}+O(1),
\]
而
\[
\log_2 B_k
=(a_0+2)\log_2 N
=k\log_2 k+O(k).
\]
故对充分大的偶数 \(k\)，式 (6) 严格大于 \(B_k\)。递归节点计数器在每次进入 Search 时递增，超过预算才中止，所以该分支至少执行 \(B_k+1\) 次递归调用，然后才返回 NOT_APPLICABLE。

最重要的是，当前伪代码在签名分支之后才运行稀疏约束、小指数关系路径和 FaithfulPointLineTransport。因此后续 Bliss 即使在常数时间内完成，也不能消除已经花费的签名搜索时间：
\[
T_{\rm full}(P_k,P_k)\ge \Omega(B_k).
\]

又因为
\[
n_k=\Theta(N^2),\qquad
\log_2 n_k=2k+O(1),
\]
可得
\[
\begin{aligned}
\log_{n_k}B_k
&=\frac{(a_0+2)\log_2 N}{\log_2 n_k}\\
&=\frac12\log_2\log_2 n_k+O(1).
\end{aligned}
\]
因此
\[
\boxed{
T_{\rm full}(n_k)
\ge
n_k^{\frac12\log_2\log_2 n_k+O(1)}
=
n_k^{\Omega(\log\log n_k)}.
}
\]

这证明的是**当前有序伪代码**的最坏情况时间下界。旧审计中“后续 fallback 可能很快，所以不能推出完整算法下界”的说法忽略了顺序执行的累积成本；只要必经的前置分支已经耗费 \(\Omega(B_k)\)，后续分支再快也无法降低总运行时间。

## 7. 有限规模回归

文件 [verify_lagrangian_signature_family.py](../experiments/verify_lagrangian_signature_family.py) 检查两个显式小例子：

- \(t=3\)：\(\sigma=[0,5,2,7,4,6,3,1]\)。验证没有非零平移共轭为平移；真正通过加法的换位方向只有 \(w=5\in U\)；并对全部 \(168\) 个 \(A\in GL(3,2)\) 和 \(j=0,1,2\) 验证完整块签名 histogram 不变。
- \(t=4\)：\(\sigma=[0,4,1,9,2,13,3,11,12,10,7,6,5,15,14,8]\)。验证没有非零平移共轭为平移，且所有非零辛换位方向均不能通过加法测试。

这些有限检查用于防止伪代码/公式实现错误；渐近结论来自第 2 节的随机置换存在性证明和第 3–6 节的结构论证。

## 8. 结论及优化方向

- **已证明：** 当前 SolvePointLine 伪代码存在 \(n^{\Omega(\log\log n)}\) 的最坏情况输入族。
- **未证明：** 该下界不是 PointLine 同构问题本身的下界，也不是 Bliss 后端的下界；不能据此推断任何更优算法都必须花费该时间。
- **优化重点：** 必须改变签名搜索的枚举方式或控制流。最直接的方向是识别式 (4) 产生的子空间群作用，以 stabilizer chain / 生成元压缩替代对 \(\operatorname{GL}(t,2)\) 个部分映射的逐个枚举。另一条工程路线是让精确关系图后端在签名预算耗尽前接管，但这只能移除本证明所针对的前置成本，不能自动给出新的全局上界。

因此，下一阶段应当以这族输入作为优化回归目标：**修改后的算法必须避免逐个访问 \(|\operatorname{GL}(t,2)|\) 个深度-\(t\) 节点，同时保持完整 transporter 与自同构生成元的精确性。**
