# Bliss 有色图 transporter 后端

本仓库现在包含一个可执行的有色图同构后端：`gi_research.bliss_backend.colored_graph_transport`。它使用 `python-igraph` 暴露的 Bliss 算法，返回：

- 一个源辅助图到目标辅助图的同构映射（若存在）；
- 源辅助图完整自同构群的一组生成元；
- Bliss 计算的自同构群阶；
- 编码前后的节点数、边数和生成元统计。

这不是新的 GI 理论算法，也不提供多项式最坏时间保证；它是把前文忠实辅助图实际交给一个成熟的 exact GI 实现。

## 1. 为什么需要边细分

Bliss 的 Python API 接收顶点颜色。PointLine 忠实辅助图是有色边图：LEFT、RIGHT、SUM、SLOT-VALUE 等边角色不可丢弃。对每条原始带色边 $e=\{u,v\}$，新增一个细分顶点 $z_e$，颜色记为
\[
\operatorname{color}(z_e)=(\textsf{EDGE},\operatorname{color}(e)),
\]
并加入普通边 $uz_e,vz_e$。原始顶点颜色统一加上 NODE 命名空间：
\[
\operatorname{color}(u)=(\textsf{NODE},\operatorname{color}_{\mathcal A}(u)).
\]
NODE 与 EDGE 命名空间严格分离。每条有色边都对应唯一细分点，因此不会出现多重边；不同边颜色即使连接同一对原始端点，也会成为不同颜色的细分点。

源、目标两图的节点颜色和边颜色使用联合调色板压缩成相同整数编号。这样 Bliss 的顶点颜色相等恰好等价于原始角色颜色相等。

## 2. 精确性与群生成元提升

设 $S(\mathcal A)$ 是上述细分图。

**同构对应。** 任一原始有色图同构 $f:\mathcal A_X\to\mathcal A_Y$ 唯一延拓到细分图：原始顶点按 $f$ 搬运，每个边细分点搬运到对应像边的细分点。反过来，细分图同构必须保持 NODE/EDGE 颜色，故限制到原始顶点得到双射 $f$；边细分点的两个原始邻居和其 EDGE 颜色保证 $f$ 保持每一条带色边。因此
\[
\mathcal A_X\cong\mathcal A_Y
\iff
S(\mathcal A_X)\cong S(\mathcal A_Y).
\]

**自同构群对应。** 每个细分图自同构唯一由其在原始顶点上的限制决定：一个细分点由其两个原始端点及边颜色唯一确定。因此限制映射
\[
\operatorname{Aut}(S(\mathcal A))
\longrightarrow \operatorname{Aut}(\mathcal A)
\]
是群同构。Bliss 返回的细分图自同构生成元，逐个限制到原始顶点后，仍然生成完整原始有色图自同构群；不会丢失一个隐藏核。

后端对 Bliss 返回的跨图映射及每个限制后的自同构生成元都再次执行原始节点颜色、节点双射和带色边集合核验。若核验失败会抛出异常，而不会返回未经验证的结果。

## 3. API

~~~python
from gi_research.bliss_backend import colored_graph_transport

result = colored_graph_transport(source_aux, target_aux)

if not result.isomorphic:
    print("not isomorphic")
else:
    representative = result.mapping
    source_generators = result.automorphism_generators
    group_order = result.automorphism_order
~~~

输入结构为：

~~~python
{
    "nodes": {node_key: node_color, ...},
    "edges": {(frozenset({u, v}), edge_color), ...},
}
~~~

颜色支持 `None`、布尔值、整数、浮点数、字符串、bytes、tuple、list、set 和 mapping。节点键必须可哈希；图必须无自环，且不允许同一端点对重复出现完全相同颜色的边。不同颜色的平行关系通过不同的细分点编码。

`mapping` 是从源原始节点键到目标原始节点键的字典。每个自同构生成元也是源原始节点键上的字典。对 PointLine 忠实图，地址置换可从 `mapping[("ADDRESS", q)]` 读取。

依赖安装：

~~~bash
python -m pip install -r requirements-gi.txt
python3 experiments/test_bliss_backend.py
~~~

## 4. 测试覆盖

集成测试对两个二维辛分量的 $k=4$ 忠实辅助图执行：

1. 源到目标的精确 Bliss 同构，并验证诱导的地址映射保持加法和完整 binary 表；
2. 计算源自同构群生成元，逐个验证其诱导的地址置换，并检查这些地址置换生成群的阶与 Bliss 的群阶相同；
3. 修改一个地址颜色，要求后端拒绝；
4. 修改一条 LEFT 边的颜色，要求后端拒绝；
5. 对称化两个分量槽，验证自同构群阶从 $36$ 变为 $72$，并验证返回生成元确实生成该群。

GitHub Actions 同时运行原有参考测试和该后端集成测试。当前 $k=6$、两个二维辛分量加二维剩余空间的回归中，原始忠实辅助图有 $8398$ 个节点和 $20945$ 条带色边；边细分后的 Bliss 图有 $29343$ 个顶点和 $41890$ 条边。$k=8$、两个二维辛分量加四维剩余空间的回归中，原始辅助图有 $131866$ 个节点和 $329546$ 条带色边；Bliss 图有 $461412$ 个顶点和 $659092$ 条边。两个实例均返回 $4$ 个源自同构生成元并计算群阶 $36$；测试逐一核验生成元诱导的地址置换，并验证跨图映射保持加法和完整 binary 表。

后端也测试了没有任何真辛换位分量的拉格朗日共轭障碍：此时将整个隐藏辛空间作为剩余空间 $W$，忠实图仍能构造。$k=4$ 回归的 PointLine 线性自同构群为平凡群，Bliss 正确返回恒等映射、零个非平凡生成元和群阶 $1$。因此忠实编码不依赖于先找到真换位；分量数可以为零、一或多个。

## 5. 复杂度与限制

边细分把 $v$ 个原始顶点、$e$ 条带色边的辅助图变为 $v+e$ 个顶点、$2e$ 条无色边。忠实 PointLine 辅助图满足 $v,e=O(n)$，因此 Bliss 输入仍有 $O(n)$ 个顶点和 $O(n)$ 条边。

Bliss 是精确的 canonical-labeling / automorphism-group 算法，但一般图同构的最坏时间仍可能是指数级；igraph C 手册也将 Bliss 同构和自同构生成元计算的时间复杂度列为 exponential。实际性能通常明显优于本仓库原先的 Python 个体化—细化参考实现，但不能据此声称多项式最坏复杂度。若需要一般图的理论准多项式上界，应改接 Babai 型理论算法或另行证明后端界；当前 Bliss 适合作为可执行的工程后端和实验基线。

依赖由外部 `python-igraph` 包提供，仓库不复制或修改 Bliss/igraph 源码。其上游许可证与版本信息应随部署依赖一并保留。
