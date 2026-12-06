# 多个真辛分量的粗轨道 profile（历史预筛选）

本文件记录早期“匿名分量 profile 图”尝试。它按分量标记点、剩余空间向量点、一元记录和二元记录构图；每个分量只记录单向量的零/非零轨道及有序向量对的六种辛轨道类型。这个 profile 能在多分量输入上快速比较局部轨道直方图，并且在若干小实例中成功恢复了分量排列。

**重要更正：这个粗 profile 图不是精确 transporter。** 它把不同记录中出现的实际分量向量身份压掉了，因此不能保证存在一个共同的辛等距同时实现所有记录。逐条 pair-orbit 类型相同只说明局部两两关系一致，不说明整个向量配置有同一个线性实现。

例如在维数至少六的辛空间中，取三个线性无关且两两正交的非零向量 $a_1,a_2,a_3$；另取两个线性无关且正交的非零向量 $b_1,b_2$，并令 $b_3=b_1+b_2$。两组三元组的每一对都是不同、非零、正交，因此逐对辛轨道类型完全相同；但第一组线性无关，第二组线性相关，不存在一个线性辛等距把前一有序三元组映到后一有序三元组。故只用 pair-orbit histogram 的辅助图可能接受一个没有全局一致分量映射的候选。

因此，本文件中旧版
\[
1\to K=\prod_i Sp(S_i)\to\operatorname{Aut}(P)
\to\operatorname{Aut}(\mathcal A_P)\to1
\]
以及“任意辅助图同构都可任取分量辛等距提升”的说法，**不应作为已证明结论使用**。同样，粗 profile 图的辅助自群阶不一定是原 PointLine 自群对 $K$ 的商群阶。

## 正确的精确方案

当前精确方案改用[忠实分量辅助图运输](pointline-faithful-component-transport.md)：

- 保留每个分量中的实际向量节点和辛配对边；
- 用地址槽节点把每个 PointLine 地址的实际分量投影连到这些向量节点；
- 保留每个地址的 unary 颜色及每个有序地址对的完整 binary/线颜色；
- 显式加入加法记录 $q,r,q+r$，确保诱导的地址映射确实线性。

这样同一个分量辛等距必须同时搬运所有投影，且辅助图同构与 PointLine 同构严格等价：
\[
\operatorname{Aut}(P)\cong\operatorname{Aut}(\mathcal F_P).
\]
辅助图规模为 $O(N^2)$ 个点和 $O(N^2)$ 条边，即相对于原物理图阶 $n=\Theta(N^2)$ 为 $O(n)$。这避免了显式枚举同型分量的阶乘排列，但仍需要一个有色图同构后端；不意味着一般 GI 后端已变成多项式时间。

## 粗 profile 的有限测试状态

参考脚本仍保留粗 profile 构造器和小实例 IR 测试，作为快速预筛选实验。三个二维分量的例子中，粗 profile 有 $125$ 个 pair records、$137$ 个节点和 $532$ 条边；两个二维分量加二维剩余空间的例子有 $400$ 个 pair records、$422$ 个节点和 $1551$ 条边。这些数字只说明 profile 编码在这些实例上能反映预期的分量排列和残余运输，不构成精确 transporter 的正确性证明。

精确 transporter 的实现与回归见 `experiments/pointline_sparse_basis.py` 中的 `build_faithful_component_auxiliary_structure` 和 `test_faithful_component_auxiliary_transport`。有界 individualization-refinement 后端只用于小规模穷举核验；生产级有色图 GI transporter 仍未接入。
