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

**尚未完全解决的是坐标恢复：** 给定一个任意线性重标号后的 Gold-cube 置换表，如何在多项式时间恢复它与标准 \(x^3\) 的线性等价，而不先枚举 \(GL(t,2)\)。本文件给出一个 Jacobian/EA-recovery 路线，并在第 4.2 节证明了所需的三探针刚性定理。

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

刚性定理使算法不需要搜索源参考三元组：直接固定规范域中的 \(w=(1,\alpha,\alpha^2)\)，只枚举目标侧独立三元组 \(v\)，至多 \(O(2^{3t})\) 个。每个候选只解一个含 \(2t^2\) 个二元未知量的线性系统，正确候选的解空间必为零维。即使对每个零维候选都做一次 \(O(2^t\operatorname{poly}(t))\) 的完整函数核验，总费用也不超过
\[
O(2^{4t}\operatorname{poly}(t)).
\]
而原 PointLine 图阶 \(n=\Theta(2^{4t})\)，因此 quotient canonicalization 是 \(O(n\operatorname{polylog}n)\) 的确定性多项式时间算法。

### 4.2 三探针刚性定理：完整证明

在规范域坐标中取本原元 \(\alpha\)，参考三元组为
\[
w_1=1,\qquad w_2=\alpha,\qquad w_3=\alpha^2.
\]
把未知二元线性映射写成线性化多项式
\[
X(z)=\sum_{j=0}^{t-1}x_jz^{2^j},\qquad
Y(z)=\sum_{j=0}^{t-1}y_jz^{2^j},
\]
下标模 \(t\)。因为
\[
J_\sigma(w)(z)=w^2z+wz^2,
\]
方程 \(XJ_\sigma(w)=J_\sigma(w)Y\) 的 \(z^{2^j}\) 系数给出
\[
x_jw^{2^{j+1}}+x_{j-1}w^{2^{j-1}}
=w^2y_j+w y_{j-1}^2. \tag{G1}
\]
而 pin 条件 \(Y(1)=1\) 给出
\[
\sum_{j=0}^{t-1}y_j=1. \tag{G2}
\]
我们将证明：仅用三个 Jacobian 方程和这个单独的 pin，已经强制 \(X=Y=I\)。因此加入 \(Y(\alpha)=\alpha,Y(\alpha^2)=\alpha^2\) 只会增加约束。

令
\[
a_j=\alpha^{2^{j-1}},\qquad D_j=a_j^4+a_j.
\]
将 \(w=1,\alpha,\alpha^2\) 的三组 (G1) 分别记为 \(E_0,E_1,E_2\)。由于 \(\alpha\) 本原且 \(2^t-1>3\)，每个 \(a_j\) 的乘法阶都是 \(2^t-1\)，故 \(D_j=a_j(a_j^3+1)\ne0\)。

对 \(E_1\) 加上 \(a_jE_0\)，消去 \(x_{j-1}\)，得到
\[
D_jx_j+(a_j+\alpha^2)y_j+(a_j+\alpha)y_{j-1}^2=0. \tag{G3}
\]
对 \(E_2\) 加上 \(a_j^2E_0\)，得到
\[
D_j^2x_j+(a_j^2+\alpha^4)y_j+(a_j^2+\alpha^2)y_{j-1}^2=0. \tag{G4}
\]
用 \(D_j\) 乘 (G3)，再与 (G4) 相加，消去 \(x_j\)，得
\[
(a_j+\alpha^2)(a_j^4+\alpha^2)y_j
+
(a_j+\alpha)(a_j^4+\alpha)y_{j-1}^2=0. \tag{G5}
\]

现在逐项分析 (G5)：

- \(j=1\) 时 \(a_1=\alpha\)，第二项系数为零，第一项系数
  \((\alpha+\alpha^2)(\alpha^4+\alpha^2)\ne0\)，故 \(y_1=0\)。
- \(j=t-1\) 时 \(a_{t-1}^4=\alpha\)，第二项系数为零，第一项系数非零，故 \(y_{t-1}=0\)。
- 对 \(3\le j\le t-2\)，两个系数都非零。因为 \(\alpha\) 的 Frobenius 轨道长度为 \(t\)，等式 \(a_j=\alpha,\alpha^2\) 只分别发生在 \(j=1,2\)，而 \(a_j^4=\alpha,\alpha^2\) 只分别发生在 \(j=t-1,0\)。

还需确定 \(y_2\)。在 (G3) 中取 \(j=1\)：此时 \(a_1=\alpha\)，且 \(y_1=0\)，所以 \(D_1x_1=0\)，即 \(x_1=0\)。取 \(j=2\)：此时 \(a_2=\alpha^2\)，且 \(y_1=0\)，所以 \(D_2x_2=0\)，即 \(x_2=0\)。再用 \(E_0\) 的 \(j=2\) 项
\[
x_2+x_1=y_2+y_1^2
\]
得到 \(y_2=0\)。

于是 (G5) 对 \(j=3,\ldots,t-2\) 递推给出
\[
y_3=\cdots=y_{t-2}=0.
\]
结合前两步，所有 \(y_j\)（\(j\ne0\)）均为零。由 (G2) 得 \(y_0=1\)，即 \(Y=I\)。

最后 \(E_0\) 变成
\[
x_j+x_{j-1}=
\begin{cases}
1,&j=0,1,\\
0,&2\le j\le t-1.
\end{cases}
\]
已知 \(x_1=0\)，从 \(j=1\) 得 \(x_0=1\)，再由 \(j=2,\ldots,t-1\) 逐项得到 \(x_2=\cdots=x_{t-1}=0\)。因此 \(X=I\)。

这就证明了
\[
\boxed{
\dim_{\mathbb F_2}
\{(X,Y):XJ_\sigma(w_i)=J_\sigma(w_i)Y,\ Yw_i=w_i,\ i=1,2,3\}=0.
}
\]
事实上证明只使用了 \(Y(1)=1\) 这一条 pin。

### 4.3 对任意线性重标号的刚性保持

若观测函数
\[
f=A_0\circ\sigma\circ B_0
\]
且 \(B_0\) 可逆，则把标准三元组 \(w_i\) 送到观测坐标的
\[
\widetilde w_i=B_0^{-1}w_i.
\]
由 Jacobian 变换公式
\[
J_f(\widetilde w_i)=A_0J_\sigma(w_i)B_0
\]
可知，映射
\[
(X,Y)\longmapsto
(A_0^{-1}XA_0,\ B_0YB_0^{-1})
\]
给出观测坐标下恒等猜测系统与标准系统之间的线性双射。因此 \((\widetilde w_1,\widetilde w_2,\widetilde w_3)\) 也是刚性三元组。

所以 CanonicalizeGoldCube 可以枚举所有有序独立源三元组，找到第一个零维系统；该搜索至多 \(O(q^3)\) 次。固定该刚性三元组后，再枚举目标三元组并解 EA-recovery 线性系统。正确目标三元组的解空间也必为零维，因此无需对指数大的解空间做回溯。


## 5. 从 quotient canonicalization 提升到完整 PointLine transporter

本节补上从 quotient 函数恢复到物理 PointLine 坐标的 lift。它说明 Gold-cube 专用终端不仅能分类隐藏群交，还能在完整 PointLine 结构上构造 transporter 和源自同构群生成元。

### 5.1 物理坐标中的分解

设 \(\alpha:V\to E\) 是从物理 PointLine 地址到隐藏辛空间的地址双射，且
\[
b(x,y)=\omega(\alpha(x),\alpha(y)).
\]
计算加法根 \(R\)，并取物理线性分解
\[
V=R\oplus W.
\]
令 \(L=\alpha(R)\)，它是隐藏辛空间中的 Lagrangian。取任意 Lagrangian 补空间 \(L'\)，并选取互为对偶的基，将
\[
E=L\oplus L'\cong K\oplus K^*
\]
写成标准辛坐标。

因为 \(R\) 是加法根，\(\alpha|_R\) 是线性同构。记其矩阵为 \(P:R\to K\)。对每个商向量 \(\xi\in V/R\)，选取线性 section \(s(\xi)\in W\)，并分解
\[
\alpha(s(\xi))=(\gamma(\xi),f(\xi)).
\]
于是对所有 \(u\in R\)，
\[
\alpha(u+s(\xi))=(Pu+\gamma(\xi),f(\xi)). \tag{PL1}
\]
函数 \(f:V/R\to K^*\) 是置换：若两个商向量有相同的第二坐标，则它们的地址相差一个 \(L=\alpha(R)\) 元素，由 \(\alpha\) 的单射性可知两个商向量相同。

### 5.2 线性纤维偏移方程

在结构化 Gold-cube 输入中，存在一个线性映射 \(M:V/R\to K\) 和一个对称线性映射 \(H:K^*\to K\)，使
\[
\boxed{\gamma(\xi)+M\xi=Hf(\xi)\quad\forall\xi\in V/R.} \tag{PL2}
\]
这是关于 \(M,H\) 的二元线性方程组；要求 \(H\) 对称也是线性约束。未知数数量为 \(t^2+t(t+1)/2\)，方程数量为 \(t2^t\)，故可在 \(\operatorname{poly}(2^t,t)\) 时间内精确求解。若不存在解，终端安全返回 NOT_APPLICABLE。

为何结构化输入必有解？在标准模型中，任意隐藏辛变换将 Lagrangian 映到 Lagrangian，其相对任意选定补空间的差恰是一个对称 shear \(H\)；物理线性坐标变换的跨块则贡献一个线性项 \(M\xi\)。因此 (PL2) 正好吸收所有隐藏对称 shear 和物理跨块偏移。

用 \(P^{-1}M\) 修改物理 section：
\[
s'(\xi)=s(\xi)+P^{-1}M\xi.
\]
由 (PL1)–(PL2)，
\[
\alpha(u+s'(\xi))=(Pu+Hf(\xi),f(\xi)).
\]
定义隐藏对称辛 shear
\[
\theta_H(u,\eta)=(u+H\eta,\eta).
\]
因为 \(H\) 对称，\(\theta_H\) 保持标准辛形式；并且在特征二下 \(\theta_H^{-1}=\theta_H\)。因此
\[
\theta_H^{-1}\alpha(u+s'(\xi))=(Pu,f(\xi)). \tag{PL3}
\]

### 5.3 构造标准化线性映射

由 quotient canonicalizer 得到可逆线性映射 \(L_i,L_o\)，满足
\[
f=L_o\circ\sigma\circ L_i^{-1}.
\]
定义
\[
\varphi_{L_o}(u,\eta)=(L_o^{-\mathsf T}u,L_o\eta),
\]
它是标准辛空间上的线性辛变换。再定义物理线性映射
\[
\boxed{
N(u+s'(\xi))=
\bigl(L_o^{\mathsf T}Pu,\ L_i^{-1}\xi\bigr).
} \tag{PL4}
\]
直接代入可得
\[
\varphi_{L_o}\pi N(u+s'(\xi))=(Pu,f(\xi))
=\theta_H^{-1}\alpha(u+s'(\xi)).
\]
所以
\[
\alpha=\theta_H\circ\varphi_{L_o}\circ\pi\circ N.
\]
前两个因子都是辛线性变换，故它们不改变私有辛关系。于是 \(N\) 是从当前 PointLine 输入到标准 Gold-cube PointLine 模型的完整线性同构。

### 5.4 transporter 与完整自同构群

对源、目标两侧分别执行上述过程，得到 \(N_P,N_Q\)。两侧都标准化到同一个 \(\pi(u,\xi)=(u,\xi^3)\)，因此跨图 transporter 可取
\[
\boxed{T=N_Q^{-1}N_P.}
\]
对源标准模型，完整自同构群由
\[
g_\alpha(u,\xi)=(\alpha^{-3}u,\alpha\xi),\qquad
g_F(u,\xi)=(u^2,\xi^2)
\]
生成。故源物理 PointLine 的完整生成元为
\[
N_P^{-1}g_\alpha N_P,\qquad N_P^{-1}g_FN_P.
\]
终端最后逐项验证 \(T\) 保持三点线加法和完整 unary/binary 表，并验证两个生成元保持源表。任何验证失败都返回 NOT_APPLICABLE，而不返回不完整结果。

这就完成了 Gold-cube 结构族的 PointLine 级精确 lift：不只恢复 quotient 群交，而是输出一个完整 transporter 和整个源自同构群的两个生成元。

## 6. 复杂度影响

一旦 quotient EA-recovery 恢复出线性等价
\[
f=L_o\circ\sigma\circ L_i^{-1},
\]
便可将第 1 节的两个 Gold 生成元通过 \(L_i,L_o\) 共轭回观测坐标，再按辛对偶关系恢复 Lagrangian 另一侧的作用。第 2 节证明了不存在额外对称剪切，因此输出的正是完整 PointLine 自群生成元。

三探针刚性已由第 4.2 节证明。源刚性三元组搜索与目标三元组搜索各至多枚举 (O(q^3)) 个三元组；每个候选只需求解一个 (operatorname{poly}(t)) 规模的二元线性系统，完整函数核验至多 (O(q)) 次。保守总费用为 (O(q^4\operatorname{poly}(t))=O(n\operatorname{polylog}n))，其中 (n=\Theta(q^4))。因此 Gold-cube quotient 的线性等价恢复已有确定性多项式时间算法，不需要枚举 (GL(t,2))，更不需要枚举 (GL(2t,2))。

这会**规避当前全 GL 枚举下界族**，但不会自动证明任意 GI 输入有多项式时间算法；其他 quotient APN 函数及非 Gold 群交仍需单独处理。

## 7. 有限验证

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

默认 CI 对维数五抽样验证；`--exhaustive` 会穷举全部 26,040 个有序独立三元组。t=9 的真子域反例也被显式测试。有限测试用于核对公式；三探针刚性本身由第 4.2 节的代数消元证明，不依赖实验外推。
