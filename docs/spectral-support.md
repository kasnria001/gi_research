# 严格谱端点与可核验的支撑回填

在稳定具名色类的零和空间上做原研究的严格端点检验。对可直接认证为树和单环的物理支撑，比较支撑关联图即可解完整请求。带可移动名字池的通用谱定理使用另一份桥树论证。 [谱端点与实际支撑](https://github.com/kasnria001/gi_algorithm/blob/28951564b60baf7cd959b5adaa677084bdbaae3d/docs/uniform-equitable-minus-two-clock.md) · [用奇数见证恢复星](https://github.com/kasnria001/gi_algorithm/blob/28951564b60baf7cd959b5adaa677084bdbaae3d/docs/finite-signed-indefinite-obstructions.md#开孪生去重及如何从普通线图识别每一枚星)

## 有理端点和实际关联表

对每色 $C$ 取首点 $p_C$。把每个 $u\in C\setminus\lbrace p_C\rbrace$ 的向量 $e_u-e_{p_C}$ 作为 $B$ 的一列。任选基不会影响正定性。稳定性使 $W=\operatorname{im}B$ 成为邻接不变空间。对原图用 $A+2I$ 检验，对补图用 $I-A$ 检验，因为在 $W$ 上补邻接为 $-I-A$。

~~~text
Positive(K):
    keep the matrix entries as reduced rational numbers
    for i = 0,...,number of rows - 1:
        if K[i,i] ≤ 0: return false
        update every trailing entry K[j,k] with j,k>i to
            K[j,k] - K[j,i]*K[i,k]/K[i,i]
    return true

SpectralSupport(X,cX,Y,cY):
    for view in original, complement:
        form B_X and B_Y from the stable color classes on each side
        form K_X = transpose(B_X)*(A_X+2I)*B_X, and similarly K_Y
            here A_X,A_Y are the adjacency matrices of this view
        sx,sy ← Positive(K_X),Positive(K_Y)
        if sx differs from sy: return []
        if not sx: continue
        U,V ← RootSupport(A_X,cX),RootSupport(A_Y,cY)
        if exactly one succeeds: return []
        if both succeed:
            a ← MatchComponents(U,U.colors,Components(U),
                                V,V.colors,Components(V),SupportComponent)
            if a is empty: return []
            restrict its representative and source generators to the physical columns
            return that answer
    return FAIL

RootSupport(G,c):
    R ← incidence graph containing one vertex of color [physical,c[u]] per u
    for each connected component C of G:
        group its vertices by equality of their open-neighbor sets within C
        form the simple quotient Q on these groups, with edges given by original bits
        for each edge x,y of Q:
            S_xy ← {x,y}
            for each z adjacent in Q to x and y:
                if some w outside {x,y,z} is adjacent to 1 or 3 of x,y,z:
                    add z to S_xy
        create one support symbol for each different set S_xy
        for each quotient point q:
            let U be the symbols whose sets contain q
            if |U|>2: return FAIL
            add 2-|U| symbols private to q so it has exactly two
            in R join every physical column of q to these two symbols
    color all support symbols by a single fresh role
    for every distinct physical column pair u,v:
        require G[u,v] equals the number of common support symbols modulo 2
    for each connected component of R:
        require its edge count is at most its vertex count
    return R, or FAIL if a requirement fails
~~~

正定消元的主元和剩余表项是原整数子式之比，因而位长和运算成本为显式输入的多项式。所有列、开邻域类、星集合和私有支撑由真实物理关系构造。任一物理同构按这些集合映射，并把同一商点的私有符号任意配对，可延拓到 $R$。反向从关联交数的奇偶读回全部边，角色读回物理点和颜色。删除无物理意义的核时，只需把代表及源生成元限制到物理列。每个连通支撑关联图的边数至多点数，所以只需处理树和单环。

## 支撑分量的完整对应

为有根树编码时，共用一份字典，键为根色和排序后的孩子码列表。在每棵树内，先以栈记录各点的父与孩子，再按反向访问顺序取码，首次出现的键用下一个整数。码的相等恰好是有根同构。若有若干棵树，所有编码和比较都复用这份共同字典。

~~~text
TreeAlign(T,u,U,v):
    require equal rooted codes for u and v
    write u mapped to v
    group both child lists by code and pair in increasing physical order within each group
    extend the map to each child pair by TreeAlign
    return the union

TreeGenerators(T,u):
    S ← union of TreeGenerators on the children, each extended by identity
    for every group of children of equal code:
        for two consecutive children a,b in that group:
            f ← TreeAlign(T,a,T,b)
            append the swap of the two entire subtrees using f and inverse(f)
    return S

SupportComponent(T,c,U,d):
    if the orders or numbers of edges differ: return []
    if both have one fewer edge than vertex:
        obtain their centers by removing all current leaves in each round
            while more than two vertices remain
        for a single-center tree use the center as root
        for two centers subdivide their edge by a new root with a fresh role
        encode both rooted trees in the shared dictionary
        if their root codes differ: return []
        return TreeAlign and TreeGenerators at these roots,
            removing the added roots from the output maps
    else:
        in each component repeatedly peel vertices of current degree ≤1
        the unpeeled vertices form its unique cycle
        if the cycle lengths differ: return []
        in each cycle start with the least vertex and its least cycle neighbor
            extend by taking the next cycle neighbor other than the predecessor
        remove the cycle edges from each graph
        root every remaining tree at its cycle vertex and assign shared codes
        K ← union of TreeGenerators of all source trees, extended by identity
        for each target image of the first source cycle point and each direction:
            if all cycle positions have matching root codes in that alignment:
                add [union of the TreeAlign maps on these pairs, K]
                    to the complete coset accumulator
        return the accumulator
~~~

树中心是同构不变量，单环的像由相邻两点的像确定。给定根或整圈的映射后，各树的同码孩子可独立配对。内部子树群与相同孩子之间的交换生成全部固定根群。单环枚举全体两方向的对齐，合并得到整份支撑群。特征试验和上述支撑步骤都仅有多项式成本。一般严格端点证明里使用实际名字池、核投影和桥树的进一步情况，仍按配套文献的前提及回传界计费。 [证明及计费](complexity.md)
