# Gold-cube 群交：精确分类与多项式恢复路线

## 结论摘要

令 \(K=\mathbb F_{2^t}\)，\(t\ge5\) 为奇数，\(\sigma(x)=x^3\)。我们关心
\[
\mathcal I_\sigma
=\{(B,C)\in GL(t,2)^2:C\circ\sigma=\sigma\circ B\}.
\]

**精确分类已经解决：**
\[
\boxed{
B_{a,i}(x)=a x^{2^i},\qquad
C_{a,i}(y)=a^3 y^{2^i}
}
\]
其中 \(a\in K^\times\)、\(i\in\mathbb Z/t\mathbb Z\)。因此
\[
\mathcal I_\sigma\cong\Gamma L(1,2^t),
\qquad
|\mathcal I_\sigma|=t(2^t-1).
\]
这不是仅有一个上界：所有合法线性等价对都被上述参数化覆盖。

这一分类是 Kaspers 关于 Gold 函数 EL-equivalence 的定理在指数 \(2^1+1=3\) 下的直接特例。见 [Kaspers, Theorem 5.1 and Corollary 5.14](https://d-nb.info/1232911283/34)。该定理对 \(t\ge5\)、\(\gcd(1,t)=1\) 适用。\(t=3\) 另由本仓库穷举 \(GL(3,2)\) 验证。

**尚未完全解决的是坐标恢复：** 给定一个任意线性重标号后的 Gold-cube 置换表，如何在多项式时间恢复它与标准 \(x^3\) 的线性等价，而不先枚举 \(GL(t,2)\)。本文件给出一个 Jacobian/EA-recovery 路线，并把唯一剩余的证明义务明确成“三探针刚性引理”。

## 1. Gold-cube 线性等价群

写任意 \(\mathbb F_2\)-线性映射为线性化多项式
\[
B(x)=\sum_{j=0}^{t-1}b_jx^{2^j},\qquad
C(y)=\sum_{j=0}^{t-1}c_jy^{2^j}.
\]
条件 \(C(x^3)=B(x)^3\) 正是两个 Gold 函数 \(x^{2^1+1}\) 的 EL-equivalence 条件，且没有额外线性项。

Kaspers 的 Gold-EL 分类定理给出
\[
B(x)=a x^{2^i},\qquad C(y)=a^{2^1+1}y^{2^i}=a^3y^{2^i}.
\]
反过来，直接代入可得
\[
C(x^3)=a^3x^{3\cdot2^i}
=(a x^{2^i})^3=B(x)^3.
\]
所以分类是充要的。

群乘法由
\[
(a,i)(b,j)=(a\,b^{2^i},\,i+j\bmod t)
\]
给出。这正是
\[
K^\times\rtimes\operatorname{Gal}(K/\mathbb F_2)
=\Gamma L(1,2^t).
\]
若 \(\alpha\) 是 \(K^\times\) 的本原元，群只需两个生成元：
\[
m_\alpha:x\mapsto\alpha x,\qquad
F:x\mapsto x^2.
\]
相应输出作用为
\[
\alpha^3 y,\qquad y^2.
\]
因此不能再把 Gold-cube 交群当成需要枚举 \(GL(t,2)\) 的未知大群；它的完整生成元和群阶都已知。

## 2. 提升到 PointLine 完整自同构群

令 \(U=K\)、\(U^*=K\)，使用迹配对
\[
\langle \xi,u\rangle=\operatorname{Tr}_{K/\mathbb F_2}(\xi u)
\]
及辛形式
\[
\omega((u,\xi),(v,\eta))
=\operatorname{Tr}(\xi v+\eta u).
\]
定义
\[
\pi(u,\xi)=(u,\xi^3),\qquad
q\sim r\iff\omega(\pi(q),\pi(r))=1.
\]
因 \(t\) 为奇数，\(\gcd(3,2^t-1)=1\)，故 \(\pi\) 是置换。

### 2.1 加法根恢复 Lagrangian

\[
\pi(x+h)=\pi(x)+\pi(h)\quad\forall x
\]
当且仅当 \(h=(u,0)\in U\oplus0\)。所以 PointLine 加法根
\[
R=\{h:\pi(x+h)=\pi(x)+\pi(h)\ \forall x\}
\]
恰好是 \(U\oplus0\)。任何 PointLine 自同构都是线性的，并保持 \(R\)。

共轭到隐藏辛空间后，自同构必须稳定 Lagrangian \(U\)，故具有抛物形式
\[
g(u,z)=(Au+ASz,\ A^{-\mathsf T}z),
\]
其中 \(S:U^*\to U\) 对称。

### 2.2 Gold 极化强制对称剪切为零

Gold 映射的极化为
\[
\beta(x,y)=(x+y)^3+x^3+y^3=x^2y+xy^2.
\]
若物理共轭映射仍线性，则剪切部分 \(S\sigma\) 必须线性，从而
\[
S\beta(x,y)=0\quad\forall x,y.
\]
但 \(\beta\) 的值张成整个 \(K\)。证明：固定 \(x\ne0\)，令 \(y=xz\)，则
\[
\beta(x,xz)=x^3(z+z^2).
\]
而 \(\{z+z^2:z\in K\}\) 是迹零超平面 \(H_0\)。当 \(t\) 为奇数时，立方映射在 \(K^\times\) 上双射，所以像集合包含 \(H_0\) 和任意一个不同的标量倍 \(cH_0\)。两个不同超平面张成整个 \(K\)。故 \(S=0\)。

### 2.3 完整 PointLine 自群

由第 1 节，若隐藏商块 \(C=A^{-\mathsf T}\) 与物理商块 \(B\) 满足 \(C\sigma=\sigma B\)，则
\[
B(\xi)=a\xi^{2^i},\qquad C(\eta)=a^3\eta^{2^i}.
\]
在迹配对下 \(A=(C^{\mathsf T})^{-1}\)，因此
\[
A(u)=a^{-3}u^{2^i}.
\]
所以物理 PointLine 向量上的完整自同构群为
\[
\boxed{
f_{a,i}(u,\xi)=
(a^{-3}u^{2^i},\ a\xi^{2^i}).
}
\]
群阶为 \(t(2^t-1)\)，两个生成元可取
\[
g_\alpha(u,\xi)=(\alpha^{-3}u,\alpha\xi),
\qquad
g_F(u,\xi)=(u^2,\xi^2).
\]
每个向量映射按 \(\{q,r,q+r\}\) 唯一提升到 PointLine 的点、线和私有配点层。

若目标是通过已知线性 shear \(\rho\) 对源结构重标号，则完整 transporter 是
\[
\rho\operatorname{Aut}(P),
\]
而不是仅返回 \(\rho\) 一个映射。

## 3. 从任意观测坐标恢复 Gold 商函数

实际算法从私有关系图恢复一个辛地址映射
\[
\alpha:V\to E,\qquad
b(x,y)=\omega(\alpha(x),\alpha(y)).
\]
该地址只确定到一个隐藏辛线性变换，但这不会影响以下构造。

1. 计算加法根 \(R\)。对每个 \(h\)，检查所有 \(x\) 的
   \[
   \alpha(x+h)=\alpha(x)+\alpha(h).
   \]
   朴素成本 \(O(N^2)\)，其中 \(N=2^{2t}-1\)。
2. 用辛配对把 \(E/R\) 识别为 \(R^*\)，定义商函数
   \[
   f(\bar x)(r)=\omega(\alpha(x),r),\qquad r\in R.
   \]
   这是良定义的，因为 \(\alpha(R)\subseteq R\) 且 \(R\) 是 Lagrangian。
3. 对本构造，\(f\) 是 \(x\mapsto x^3\) 的输入、输出独立线性重标号。因此 \(f\) 是一个 \(t\)-bit quadratic APN permutation。

这样 Gold-cube 群交被缩减成：从一个 \(t\)-bit quadratic APN truth table 中恢复其与标准 Gold 函数的线性等价。

## 4. Jacobian/EA-recovery：多项式恢复候选

Canteaut–Couvreur–Perrin 的 quadratic EA-recovery 算法使用线性 Jacobian。对二次函数 \(F\)，记
\[
J_F(x)y=F(x+y)+F(x)+F(y)+F(0).
\]
若
\[
G=A\circ F\circ B+C
\]
且 \(A,B\) 的线性部分可逆，则
\[
J_G(x)=A_0J_F(B_0x)B_0.
\]
因此，若猜中 \(B_0v_i=w_i\)，未知矩阵 \(X=A_0^{-1}\)、\(Y=B_0\) 必须满足线性系统
\[
XJ_G(v_i)=J_F(w_i)Y,\qquad
Yv_i=w_i.
\]
系统对矩阵条目是二元线性的；求出解空间后，检查 \(X,Y\) 可逆，并对完整 truth table 验证 EA-equivalence。

Gold 是 APN，所以对所有非零 \(x\)，
\[
\operatorname{rank}J_F(x)=t-1.
\]
于是两个独立 probe 的猜测数只有
\[
(2^t-1)(2^t-2)=O(2^{2t}).
\]
Canteaut–Couvreur–Perrin 在 Gold \(x^3\) 的实验中观察到：两个 probe 的解空间维数为 \(t\)（其 Example 26 对 \(t=7\) 报告维数 7）；三个 probe 通常将其压到维数至多 1。参见 [Canteaut–Couvreur–Perrin, Section 3.4, Example 26](https://arxiv.org/abs/2103.00078)。

### 4.1 本项目的新三探针刚性检验

对一个源函数 \(F\)，先枚举独立三元组 \(w_1,w_2,w_3\)，计算“恒等猜测”系统
\[
XJ_F(w_i)=J_F(w_i)Y,\qquad Yw_i=w_i
\quad(i=1,2,3).
\]
若其解空间维数为零，则称该三元组为 *rigid probe triple*。

若找到这样的三元组，随后枚举目标侧独立三元组 \(v_1,v_2,v_3\)，解
\[
XJ_G(v_i)=J_F(w_i)Y,\qquad Yv_i=w_i.
\]
正确候选的零维性有一个直接的线性代数解释。设真实等价为
\[
f=A_0\circ\sigma\circ B_0,\qquad B_0v_i=w_i.
\]
对二次函数求极化得
\[
J_f(v_i)=A_0J_\sigma(w_i)B_0.
\]
若 \((X,Y)\) 解正确方向的目标猜测系统
\[
XJ_f(v_i)=J_\sigma(w_i)Y,\qquad Yv_i=w_i,
\]
则
\[
(XA_0)J_\sigma(w_i)=J_\sigma(w_i)(YB_0^{-1}),\qquad
(YB_0^{-1})w_i=w_i.
\]
所以映射
\[
(X,Y)\longmapsto(XA_0,YB_0^{-1})
\]
是目标猜测解空间到标准 Gold 恒等猜测解空间的线性双射。两者维数完全相同；若标准 Gold 三元组刚性，正确目标三元组也必为零维且唯一。

对真正的线性等价，正确的 \(v_i\) 会使解空间与恒等猜测系统线性同构，因此也是零维；该唯一解若可逆，再做完整 truth-table 核验即可。

这条路线有一个很好的复杂度潜力：
- 找 rigid probe triple：至多 \(O(2^{3t})\) 个三元组；
- 恢复等价：至多 \(O(2^{3t})\) 个目标三元组；
- 每个系统只含 \(2t^2\) 个二元未知量，线性代数成本为 \(\operatorname{poly}(t)\)；
- 最终完整函数核验每个候选 \(O(2^t\operatorname{poly}(t))\)。

因此若“三探针刚性引理”对 Gold cube 成立，总成本为
\[
O(2^{4t}\operatorname{poly}(t)).
\]
而原 PointLine 图阶 \(n=\Theta(2^{4t})\)，这将是 \(O(n\operatorname{polylog}n)\) 的确定性多项式时间识别器。

### 4.2.1 刚性引理的显式代数形式

在规范域坐标中取本原元 \(\alpha\)，参考三元组为
\[
w_1=1,\qquad w_2=\alpha,\qquad w_3=\alpha^2.
\]
把两个未知二元线性映射写成线性化多项式
\[
X(z)=\sum_{j=0}^{t-1}x_jz^{2^j},\qquad
Y(z)=\sum_{j=0}^{t-1}y_jz^{2^j},
\]
下标模 \(t\)。由于
\[
J_\sigma(w)(z)=w^2z+wz^2,
\]
矩阵方程 \(XJ_\sigma(w)=J_\sigma(w)Y\) 等价于对每个 \(j\)
\[
x_jw^{2^{j+1}}+x_{j-1}w^{2^{j-1}}
=w^2y_j+w y_{j-1}^2. \tag{G1}
\]
而 pin 方程 \(Yw=w\) 等价于
\[
\sum_{j=0}^{t-1}y_jw^{2^j}=w. \tag{G2}
\]
所以刚性引理精确等价于：对 \(w=1,\alpha,\alpha^2\)，循环系统 (G1)–(G2) 的唯一解是
\[
x_0=y_0=1,\qquad
x_j=y_j=0\quad(j\ne0).
\]
这是下一步应当完成的纯有限域代数证明；它不再涉及 GI 或图规约。

### 4.2.2 消去 \(X\) 后的两条线性化方程

把 (G1) 中 \(w=1,\alpha,\alpha^2\) 的三组方程分别记为 \(E_0,E_1,E_2\)。令
\[
a_j=\alpha^{2^{j-1}},\qquad D_j=a_j^4+a_j.
\]
对每个 \(j\in\mathbb Z/t\mathbb Z\)，用 \(E_1+a_jE_0\) 消去 \(x_{j-1}\)，得到
\[
D_jx_j+(a_j+\alpha^2)y_j+(a_j+\alpha)y_{j-1}^2=0. \tag{G3}
\]
同样用 \(E_2+a_j^2E_0\)，得到
\[
D_j^2x_j+(a_j^2+\alpha^4)y_j+(a_j^2+\alpha^2)y_{j-1}^2=0. \tag{G4}
\]
将 (G3) 乘以 \(D_j\)，再与 (G4) 相加，得到只含 \(y\) 的必要条件
\[
(a_j+\alpha^2)(a_j^4+\alpha^2)y_j
+
(a_j+\alpha)(a_j^4+\alpha)y_{j-1}^2=0. \tag{G5}
\]

因为 \(\alpha\) 是本原元，且 \(t\ge5\) 为奇数，\(D_j\ne0\)。另外，(G5) 中第一项系数恰在 \(j=0,2\) 为零，第二项系数恰在 \(j=1,t-1\) 为零。因此
\[
y_1=0,\qquad y_{t-1}=0,
\]
而对 \(3\le j\le t-2\)，有递推
\[
y_j=\lambda_j y_{j-1}^2,\qquad
\lambda_j=
\frac{(a_j+\alpha)(a_j^4+\alpha)}
     {(a_j+\alpha^2)(a_j^4+\alpha^2)}.
\]
令 \(\mu_2=1\)、\(\mu_j=\lambda_j\mu_{j-1}^2\)，再设 \(c=y_2\)，则
\[
y_j=\mu_j c^{2^{j-2}}\quad(2\le j\le t-2).
\]

将 \(Y(1)=1,Y(\alpha)=\alpha,Y(\alpha^2)=\alpha^2\) 代入并消去 \(y_0\)，得到两条必要的线性化方程：
\[
L_1(c):=\sum_{j=2}^{t-2}
\mu_j(\alpha^{2^j}+\alpha)c^{2^{j-2}}=0,
\]
\[
L_2(c):=\sum_{j=2}^{t-2}
\mu_j(\alpha^{2^{j+1}}+\alpha^2)c^{2^{j-2}}=0. \tag{G6}
\]
所以，**只要证明 \(L_1,L_2\) 的公共根空间为 \(\{0\}\)，三探针刚性引理就成立**：这会给出 \(c=0\)，继而 \(y_1=\cdots=y_{t-1}=0,y_0=1\)，最后由 (G3)–(G4) 和 \(E_0\) 得到 \(X=Y=I\)。

这把原来的 \(2t^2\) 个矩阵未知量问题，压缩成了一个明确的有限域线性化多项式公共核问题。它是当前最集中的证明目标。

### 4.2 尚未完成的证明义务

目前有限验证显示：
- \(t=3,5,7,9,11\)，规范三元组 \((1,\alpha,\alpha^2)\) 的恒等猜测系统零维；
- 对 \(t=5\)，穷举全部 \(26\,040\) 个有序独立三元组，系统均为零维；
- 对 \(t=7,9\)，随机独立三元组测试均为零维；
- 对 \(t=9\)，若三元组落在真子域 \(\mathbb F_8\) 中，系统维数变为 2。这说明不能随便取三元组，必须寻找能生成完整域结构的 rigid triple。

因此，**尚不能把第 4.1 节直接宣称为已经证明的多项式算法**。需要证明：对每个奇数 \(t\ge5\)，Gold-cube 商函数至少存在一个 rigid probe triple，并给出枚举搜索的完整正确性。当前最自然的候选是规范域坐标中的 \((1,\alpha,\alpha^2)\)，其中 \(\alpha\) 为本原元。

## 5. 复杂度影响

一旦 quotient EA-recovery 恢复出线性等价
\[
f=L_o\circ\sigma\circ L_i^{-1},
\]
便可将第 1 节的两个 Gold 生成元通过 \(L_i,L_o\) 共轭回观测坐标，再按辛对偶关系恢复 Lagrangian 另一侧的作用。第 2 节证明了不存在额外对称剪切，因此输出的正是完整 PointLine 自群生成元。

若第 4.1 节刚性引理成立，Gold-cube 族可在 \(O(n\operatorname{polylog}n)\) 时间内得到 transporter 和完整自群，而不需要枚举 \(GL(t,2)\)，更不需要枚举 \(GL(2t,2)\)。

这会**规避当前全 GL 枚举下界族**，但不会自动证明任意 GI 输入有多项式时间算法；其他 quotient APN 函数及非 Gold 群交仍需单独处理。

## 6. 有限验证

运行：
~~~bash
python3 experiments/gold_cube_group_intersection.py
# optional exhaustive dimension-five three-probe check
python3 experiments/gold_cube_group_intersection.py --exhaustive
~~~

脚本检查：
- \(t=3,5,7,9,11\) 的 Gold 线性等价对及群阶 \(t(2^t-1)\)；
- 两个生成元（本原乘法、Frobenius）确实生成整个群；
- \(GL(3,2)\) 的完整穷举交群恰为 \(\Gamma L(1,8)\)；
- Gold 极化值张成整个域，故隐藏对称剪切为零；
- PointLine lift 的两个生成元、完整小规模群阶和关系保持；
- Jacobian 两探针/三探针系统的有限维数实验。

默认 CI 对维数五抽样验证；`--exhaustive` 会穷举全部 26,040 个有序独立三元组。t=9 的真子域反例也被显式测试。所有这些有限测试都不替代第 4.2 节尚待完成的渐近刚性证明。
