# 第六阶段：群胚动态规划与路径无关陪集合并

## 目标

本报告尝试把继承分解产生的完整陪集分支放入群胚动态规划，以消除根层的
\[
\exp(\Theta((\log n)^2))
\]
分支费用。结论是动态规划可以安全合并状态，当且仅当状态键决定该状态的全部后继扩展集合。对一般图，构造这种短键已经等价于构造新的完整图同构证书。

## 1. 精确状态语义

物理顶点域为 \(V\)，目标域为 \(W\)。当前候选映射写成左陪集
\[
C=rK,
\]
其中 \(r:V\to W\) 是双射，\(K\leq\operatorname{Sym}(V)\) 由源侧生成元给出。已消费约束记为
\[
\Lambda=\{(\alpha_i,\beta_i)\}.
\]
状态的精确扩展集合是
\[
\operatorname{Ext}(S)=
\{\varphi\in rK:\varphi\text{ 满足原始图关系以及 }\Lambda\}.
\]

状态必须保存代表、源群生成元、原始关系、约束、商塔和活动域。只保存一个代表不能支持父层的核提升和目标扭曲。

## 2. 候选规范键

规范键试图删除路径信息，只留下对未来扩展足够的数据。

    CanonicalStateKey(S):
        C <- CanonicalCosetEncoding(S.r, S.K, S.active_domain)
        Q <- CanonicalConstraintEncoding(S.Lambda)
        T <- CanonicalTowerEncoding(S.T)
        R <- CanonicalResidualEncoding(
                 S.original_relation, S.active_domain,
                 S.colors, S.pins)
        return ExactTuple(C,Q,T,R)

哈希值不能单独作为正确性依据。严格算法必须比较无碰撞整数或符号编码。键必须保留所有尚未消费且可能被后继访问的关系位。

称键为扩展完备，当
\[
\operatorname{Key}(S_1)=\operatorname{Key}(S_2)
\Longrightarrow
\operatorname{Ext}(S_1)=\operatorname{Ext}(S_2)
\]
在规范坐标运输后成立。

## 3. 完整动态规划伪代码

RefineState 必须把当前完整陪集精确划分成后继陪集的不交并。

    GroupoidDP(S):
        key <- CanonicalStateKey(S)
        if key in Memo:
            return TransportMemoResult(Memo[key], S)

        if ImmediateReject(S):
            result <- EMPTY_COSET
            Memo[key] <- NormalizeResult(result, S)
            return result

        if Terminal(S):
            result <- ExactVerifyAndGenerateCoset(S)
            Memo[key] <- NormalizeResult(result, S)
            return result

        children <- RefineState(S)
        result <- EMPTY_COSET
        for C in children:
            child_result <- GroupoidDP(C)
            result <- ExactCosetUnion(
                result, LiftToParent(child_result,C,S))

        Memo[key] <- NormalizeResult(result, S)
        return result

    GroupoidGI(G,H):
        S0 <- InitialState(G,H)
        Memo <- empty map
        return GroupoidDP(S0)

## 4. 正确性定理

假设规范键扩展完备，RefineState 的后继扩展集合两两不交且并等于父扩展集合，LiftToParent 保持代表、核生成元和目标扭曲，终端过程返回精确完整陪集，则 GroupoidDP 返回全部图同构。

证明按活动域大小和商塔深度归纳。命中 Memo 时由扩展完备性运输旧答案。立即拒绝使用图同构必须保持的不变量。终端由精确终端假设成立。非终端状态的扩展集合是后继集合的不交并。归纳假设和陪集运输给出每个后继的真实答案，ExactCosetUnion 恢复父答案。根状态的扩展集合正是全部图同构。

## 5. 复杂度条件

令 \(x=\log(n+2)\)。若规范键构造时间、不同键总数、每个键的后继数量以及运输时间都为
\[
\exp(o(x^2)),
\]
并且每次后继严格降低一个势能，则键图动态规划的总时间为
\[
\exp(o(x^2))
\]
乘以多项式因子。这是严格的条件性算法定理，困难集中在短的扩展完备键。

## 6. 省略残余关系会错误合并

给定任意简单图 \(Z\)，构造两色顶点
\[
L=\{\ell_v\},\qquad R=\{r_v\}.
\]
加入同步边 \(\ell_vr_v\)，并对每条边 \(\{u,v\}\) 加入残余边 \(\ell_ur_v,\ell_vr_u\)。颜色和同步边强制同一顶点置换作用在两侧。

如果键只保留同步匹配和局部颜色，不保留残余跨边，则不同图 \(Z_1,Z_2\) 会得到相同键，而两侧扩展集合分别要求
\[
\pi(E(Z_1))=E(Z_1)
\quad\text{或}\quad
\pi(E(Z_1))=E(Z_2).
\]
它们一般不同，因此动态规划会错误合并状态。CFI 和强正则图说明固定阶局部摘要也不能替代残余关系。

## 7. 保留残余关系会循环回一般 GI

如果键保留完整残余矩阵，则键包含 \(\binom n2\) 个关系位和其群作用信息。同步匹配二部图满足
\[
Z_1\cong Z_2\Longleftrightarrow B_{Z_1}\cong B_{Z_2}.
\]
所以对这类键构造次平方对数的完整陪集算法，就是对一般 GI 构造同等复杂度的算法。动态规划只改变表示，没有证明根层费用下降。

用群生成元替代群元素列表只压缩表示长度。不同代表只有在相对排列属于源群时才能合并。删除相对排列会丢失目标扭曲，保留它则可能产生现有准多项式规模的状态族。

## 8. 最小缺失定理

群胚路线至少需要证明存在 CanonicalCompleteCosetKey。它应当在
\[
\exp(o((\log n)^2))
\]
位时间内构造，长度同阶，决定 Ext(S)，并能在不同路径之间提供完整陪集运输。这个定理同时包含图轨道分离、非阿贝尔商批处理和自同构核恢复。把它当黑盒只会重新命名原始 GI 难点。

## 9. 结论

GroupoidDP 是完整、声音的动态规划框架，并严格证明了路径无关记忆化的必要条件。当前没有构造扩展完备的短键。同步匹配二部图族说明简单键压缩已经退化为一般 GI，因此本报告没有声称得到目标算法。

