# 共同调色板的元组细化

`Refinement(k,[zeroes,cX,cY])` 取 `k=2` 或 `k=64`。`n=len(zeroes)`。两张颜色表各含 $n^k$ 项。元组的索引是以 `n` 为底的小端位编码，第一坐标的权重为一。输出两张新的颜色表。

~~~text
Tuples(values,k):
    r ← len(values)
    if r = 0: return []
    count ← 1
    repeat k times: count ← count*r
    result ← []
    for index from 0 through count-1:
        q ← index
        tuple ← []
        repeat k times:
            append values[q mod r] to tuple
            q ← q div r
        append tuple to result
    return result

Index(tuple,n):
    r ← 0; weight ← 1
    for value in tuple:
        r ← r + weight*value
        weight ← weight*n
    return r

RankTable(records):
    create one pair [record, original index] per entry
    sort these pairs by record and then by original index
        using the merge procedure given below
    let ranks have one zero per input record
    rank ← 0
    for i from 0 through len(records)-1:
        if i > 0 and sorted[i].record ≠ sorted[i-1].record: rank ← i
        ranks[sorted[i].original index] ← rank
    return ranks

MergeSort(L):
    if len(L) ≤ 1: return L
    split L in half and recursively sort each half
    scan the two results from their first entries
    repeatedly append the smaller current entry and advance that half
    for equal entries advance the left half first
    append the unconsumed suffix of the other half when one is exhausted
    return the merged list

Refinement(k,[zeroes,cX,cY]):
    n ← len(zeroes)
    vertices ← [0,...,n-1]
    T ← Tuples(vertices,k)
    c ← [cX,cY]
    repeat at most 2*len(T) rounds:
        records ← []
        for side in [0,1], t in T, z in vertices, in this order:
            record ← []
            for i from 0 through k-1:
                u ← a copy of t with its i-th coordinate set to z
                append c[side][Index(u,n)] to record
            append record to records
        vrank ← RankTable(records)
        signatures ← []
        for side in [0,1], ti from 0 through len(T)-1:
            t ← T[ti]
            pattern ← []
            for i from 0 through k-1:
                append the least j such that t[j] = t[i] to pattern
            representatives ← the distinct entries of pattern in increasing order
            substitution_colors ← []
            for r in Tuples(representatives,k):
                u ← [t[r[i]] for i from 0 through k-1]
                append c[side][Index(u,n)] to substitution_colors
            counts ← list of len(records) zeros
            for z from 0 through n-1:
                j ← (side*len(T)+ti)*n+z
                counts[vrank[j]] ← counts[vrank[j]]+1
            append [c[side][ti], pattern, substitution_colors, counts]
                to signatures
        next ← RankTable(signatures) split into two rows of length len(T)
        if next = c: return c
        c ← next
    return c
~~~

比较列表用字典序。逐项比较到第一个不同项，若一侧先结束，短者在前。`RankTable` 给某条记录赋的秩等于严格小于它的记录数，因此相等项同色，且重数被计入。

论文中的原始颜色向量会遍历所有坐标映射 $\tau:[k]\to[k]$。同一相等模式内，若两个映射逐坐标选到了同一个元组值，则它们产生同一个替换元组。上面的 `representatives` 只保留每个值的首次位置。每种替换元组的最小原映射编号，正是逐坐标选该首次位置所得的编号。这些最小编号的顺序与压缩后小端枚举的顺序相同。所以当两个签名的旧色和相等模式相同时，比较两个压缩向量和比较两个完整向量得到相同的第一个区别。相等模式不同时则已由更早的字段决定顺序。替换计数也与完整签名一致。用列表排序代替固定底的 Horner 整数比较保持全部秩。

每个元组最多有 `min(n,k)` 个不同值，所以压缩后枚举数至多 $n^k$，为显式颜色表长度。每轮相等类只细化。两侧合计至多 $2n^k$ 个元组，因此最多这么多轮后稳定。若完整颜色表某轮恰好相等，今后每轮仍相等，可以立即返回。这个具体过程完成主表的两个细化槽。 [对应的共同细化定义](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/ad8360c75578d35d36c40e57e672485a61d09adf/Workspace/Impl/KRefModel.lean)
