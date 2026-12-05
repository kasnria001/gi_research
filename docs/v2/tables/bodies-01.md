# 子程序体 T1–T354

给定当前表 P、地址 here 和输入 a，按以下指令执行。下标到子程序体的对应关系见[目录](../procedures.md)。

~~~text
T1(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 14]([d, x])
    if (v3 = 0):
        return P[here + 7]([d, x])
    else:
        return P[here + 8]([d, x])

T2(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 19]([d, x])
    if (v3 = 0):
        return P[here + 2]([d, x])
    else:
        if (v3 = 1):
            return P[here + 4]([d, x])
        else:
            if (v3 = 2):
                return P[here + 3]([d, x])
            else:
                return P[here + 999999]([d, x])

T3(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 24]([d, x])
    if (v3 = 0):
        return P[here + 1999998]([d, x])
    else:
        return P[here + 2999998]([d, x])

T4(P, here, a):
    d, x = a[0], a[1]
    return P[here - 3]([d, x])

T5(P, here, a):
    d, x = a[0], a[1]
    return P[here - 3]([d, [x[0], x[1], x[2], x[3], x[4], x[5], [], 0, 2, x[9]]])

T6(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 138]([d, [x[1], x[2]]])
    v4 = v3[0]
    v5 = v3[1]
    v6 = P[here + 315]([d, [x[6], v4]])
    v7 = P[here - 4](
        [
            d,
            [
                x[0],
                x[1],
                v4,
                x[3],
                x[4],
                x[5],
                (if v6 then x[6] else []),
                (if v6 then x[7] else 0),
                (if v6 then x[8] else 2),
                x[9]
            ]
        ]
    )
    if len(v7):
        v8 = v7[0]
        v9 = v7[1]
        v10 = P[here + 333]([d, [x[4], v8]])
        v11 = P[here - 4]([d, [x[0], v9, v5, x[3], v10, x[5], [], 0, 2, x[9]]])
        if len(v11):
            return [P[here + 268]([d, [v8, v11[0]]]), v11[1]]
        else:
            return v11
    else:
        return v7

T7(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 137]([d, [x[1], x[2]]])
    if P[here + 336]([d, v3[1]]):
        return 1
    else:
        if x[7]:
            if len(x[6]):
                if len(x[6][0][2]):
                    if P[here + 314]([d, [x[6], x[2]]]):
                        return 3
                    else:
                        return 2
                else:
                    return 3
            else:
                return 3
        else:
            return 3

T8(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 92]([d, x])
    if v3:
        v4 = P[here + 2]([d, x])
        v5 = v4[3]
        v6 = P[here + 5]([d, [v5[0], v5[1], v5[3], v5[4]]])
        return P[here + 282]([d, [[x[0], v4[2], v4[1], v4[0]], v6]])
    else:
        return [P[here + 279]([d, x[0]]), P[here + 97]([d, [x[0], x[1]]])]

T9(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here - 7]([d, v3[3]])
    return P[here + 281]([d, [[x[0], v3[2], v3[1], v3[0]], v4]])

T10(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 95]([d, [x[0], x[1]]])
    v4 = P[here + 103]([d, x[2]])
    v5 = [v4, P[here + 111]([d, [v4, x[0]]])]
    v6 = len(v4)
    v7 = P[here + 95]([d, [v6, [v6, P[here + 125]([d, [v5, v3[1]]])]]])
    v8 = P[here + 1]([d, [x[3], x[4], v4]])
    v9 = P[here + 2]([d, [v6, v7]])
    return [v3, v5, v6, [v6, v7, v9[0], v8[0], v8[1], v9[1], [], 0, 2, v6]]

T11(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 120]([d, [x[0], x[2]]])
    v4 = P[here + 120]([d, [x[1], x[2]]])
    v5 = P[here + 127]([d, [v3, v4]])
    return [P[here + 111]([d, [v5, v3]]), P[here + 111]([d, [v5, v4]])]

T12(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 129]([d, [x[0], 1]])
    v4 = P[here + 132]([d, [x[1], v3]])
    v5 = P[here + 194]([d, [1, v4[0]]])
    return [v3, (if (v5 = 1) then [] else [[P[here + 199]([d, x[1]]), v5, v5, 0]])]

T13(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 230]([d, [x[1][1], primitive(5, x[1]), x[0]]])
    v4 = P[here + 258]([d, [[x[2], x[3]], v3]])
    v5 = P[here + 258]([d, [[x[2], x[2]], v3]])
    if len(v4):
        return P[here + 268](
            [d, [v4[0], [x[0], P[here + 125]([d, [[P[here + 274]([d, x[0]])], v5]])]]]
        )
    else:
        return []

T14(P, here, a):
    d, x = a[0], a[1]
    return P[here + 264]([d, [P[here + 260]([d, [x[0][1], x[1]]]), x[0][0]]])

T15(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    return (1 - (v3 < (N0 + 1)))

T16(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [[], x[2], 0]])

T17(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, len(x[1]), 0, x[2]]])

T18(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return P[here]([d, [x[0], x[1], (x[2] + 1), P[here + 1]([d, [x[0], x[2], x[3]]])]])
    else:
        return x[3]

T19(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0][0], x[2], x[0][1][x[1]]]])

T20(P, here, a):
    d, x = a[0], a[1]
    return (x[1] + x[2])

T21(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    if (
        lt(
            (((((((((1 * x[9]) * x[9]) * x[9]) * x[9]) * x[9]) * x[9]) * x[9]) * x[9]) * x[9]),
            ((((((((((1 * v3) * v3) * v3) * v3) * v3) * v3) * v3) * v3) * v3) * v3)
        )
    ):
        return P[here - 14]([d, x])
    else:
        return 0

T22(P, here, a):
    d, x = a[0], a[1]
    if (x[1][3] = 1):
        if (
            lt(
                ((1 * x[0][9]) * x[0][9]),
                (((((1 * x[1][0]) * x[1][0]) * x[1][0]) * x[1][0]) * x[1][0])
            )
        ):
            if len(x[0][6]):
                if (x[0][6][0][0] < x[1][0]):
                    v3 = 0
                else:
                    v3 = 1
            else:
                v3 = 0
        else:
            v3 = 1
    else:
        v3 = 1
    if v3:
        return 1
    else:
        if P[here + 1]([d, x]):
            return 1
        else:
            return 0

T23(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 10]([d, [x[0][0], x[1][1]]])
    v4 = P[here + 13]([d, [(x[0][0] + x[1][0]), v3]])
    v5 = primitive(2, [x[0][0], v4, P[here + 13]([d, [x[1][0], []]])])
    v6 = P[here + 20]([d, [x[0][0], v5]])
    v7 = P[here + 57]([d, [0, x[1][5]]])
    return P[here + 67]([d, P[here + 61]([d, [[v7, v6], P[here + 64]([d, x[0][0]])]])])

T24(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0], P[here + 4]([d, [x[2], x[1]]])]])

T25(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, len(x[1]), 0, x[0]]])

T26(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [x[0][1][x[1]]])

T27(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, len(x[1]), 0, []]])

T28(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 1]([d, [x[0][0], x[0][1][x[1]]]])])

T29(P, here, a):
    d, x = a[0], a[1]
    return (x[1] + x[0])

T30(P, here, a):
    d, x = a[0], a[1]
    return P[here - 8]([d, [x[1][0], x[1][1], x[0]]])

T31(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 3]([d, [x[0][0], x[0][1][x[1]]]])])

T32(P, here, a):
    d, x = a[0], a[1]
    return [x[0], P[here + 4]([d, [[P[here + 1]([d, x[0]])], x[1]]])]

T33(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, x, 0, []]])

T34(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [x[1]])

T35(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[0]])
    v4 = P[here + 4]([d, [0, x[1]]])
    return P[here + 20]([d, [[v3, v4], ((x[0] * x[0]) + 1), v3]])

T36(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, x[1]])

T37(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, P[here + 5]([d, len(x)])]])

T38(P, here, a):
    d, x = a[0], a[1]
    return P[here + 4]([d, [x[1], x[0]]])

T39(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, len(x[1]), 0, 0]])

T40(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here + 1]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T41(P, here, a):
    d, x = a[0], a[1]
    return (x[1] = x[0])

T42(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, x[1], 0, x[2]]])

T43(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0][0], x[1], x[2]]])

T44(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0][0], x[0][1], x[2]]])

T45(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [[x[1], x[2]], x[0]]])

T46(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][0][x[1]]
    v4 = x[0][0][x[0][1][x[1]]]
    if (v4 < v3):
        return v4
    else:
        return v3

T47(P, here, a):
    d, x = a[0], a[1]
    if len(x[1]):
        return (P[here + 1]([d, [1, x[1]]]) + 1)
    else:
        return 0

T48(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 7]([d, [x[0][0], x[0][1][x[1]]]])])

T49(P, here, a):
    d, x = a[0], a[1]
    if x[0][0][x[1]]:
        if (x[0][1][x[1]] = x[0][1][P[here - 7]([d, [x[0][0][x[1]], x[0][0]]])]):
            return 0
        else:
            return 1
    else:
        return 0

T50(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [[], x, 0]])

T51(P, here, a):
    d, x = a[0], a[1]
    if (x[1] < x[2]):
        return x[2]
    else:
        return x[1]

T52(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0], primitive(0, [x[1], []])]])

T53(P, here, a):
    d, x = a[0], a[1]
    return P[here + 4]([d, [x, P[here + 1]([d, len(x)])]])

T54(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here + 1]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T55(P, here, a):
    d, x = a[0], a[1]
    return (x[0][x[1]] = 1)

T56(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0], P[here - 7]([d, x[1]])]])

T57(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[1], x[0]]])

T58(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0][1], P[here + 1]([d, [x[1], x[0][0]]])]])

T59(P, here, a):
    d, x = a[0], a[1]
    return x[0][x[1]]

T60(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, x[0], 0, []]])

T61(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [x[0][1]])

T62(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[0]])
    v4 = P[here + 33]([d, len(v3)])
    v5 = P[here + 36]([d, [[v3, x[1]], v4]])
    v6 = P[here + 45]([d, v5])
    v7 = P[here + 50]([d, [v6, v5]])
    v8 = P[here + 54]([d, [v3[v7], v3]])
    v9 = P[here + 58]([d, [[x[1], v8], v4]])
    return [v8, v9]

T63(P, here, a):
    d, x = a[0], a[1]
    return (x[0][1][x[1]] * P[here + 1]([d, [x[0][0][x[1]], x[0][0]]]))

T64(P, here, a):
    d, x = a[0], a[1]
    return len(P[here + 1]([d, x]))

T65(P, here, a):
    d, x = a[0], a[1]
    return (x[0][0][x[1]] - x[0][1][x[1]])

T66(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [0, x[0], P[here + 20]([d, x[2]]), x[1], x[2]]])
    return P[here + 24]([d, [0, v3]])

T67(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0], x[1], [[x[2], P[here + 19]([d, x[4]])]], x[3]]])

T68(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, x[3], 0, x[2]]])

T69(P, here, a):
    d, x = a[0], a[1]
    if (x[1] < len(x[2])):
        return P[here + 1]([d, [[x[0], x[2][x[1]]], x[0][1], x[2]]])
    else:
        return x[2]

T70(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 15]([d, [x[0][0][0], x[2], x[0][1][0]]])
    if (P[here + 1]([d, [v3, x[1]]]) < len(x[1])):
        return x[1]
    else:
        return concat(x[1], [[v3, P[here + 5]([d, [x[2], x[0][1][1]]])]])

T71(P, here, a):
    d, x = a[0], a[1]
    return P[here + 5]([d, [x[0], x[1][0]]])

T72(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, len(x[0]), 0, (len(x[0]) = len(x[1]))]])

T73(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        return (x[0][0][x[1]] = x[0][1][x[1]])
    else:
        return 0

T74(P, here, a):
    d, x = a[0], a[1]
    return P[here - 10]([d, [x[1], x[2]]])

T75(P, here, a):
    d, x = a[0], a[1]
    return x[1][0]

T76(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 259]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T77(P, here, a):
    d, x = a[0], a[1]
    if len(x):
        return [x[0], P[here + 1]([d, x[1]])]
    else:
        return x

T78(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [[], x[1], [x[0], [x[1][0]]]]])

T79(P, here, a):
    d, x = a[0], a[1]
    if primitive(1, [x[1], x[2]]):
        return x[1]
    else:
        return [x[1][0], concat(x[1][1], [x[2]])]

T80(P, here, a):
    d, x = a[0], a[1]
    if len(x[1]):
        v3 = P[here + 10]([d, [[x[0][2], x[0][0]], x[0][3][1]]])
        v4 = P[here + 14]([d, [[P[here + 24]([d, x[0][1]]), x[0][0]], x[0][3][1]]])
        v5 = [(x[0][0] + x[0][1]), v3]
        v6 = primitive(2, [x[0][0], v5, x[1][1]])
        v7 = P[here + 17]([d, [x[0][0], v6]])
        v8 = primitive(3,
            [
                v5,
                [(x[0][0] + x[0][1]), v4],
                P[here + 1]([d, [P[here + 24]([d, x[0][0]]), x[1][0], x[0][0]]])
            ]
        )
        return [P[here + 27]([d, [v8[0], P[here + 24]([d, x[0][0]])]]), v7]
    else:
        return []

T81(P, here, a):
    d, x = a[0], a[1]
    return P[here - 8]([d, [x[1], P[here - 169]([d, [x[0][0], x[1]]]), x[0][1]]])

T82(P, here, a):
    d, x = a[0], a[1]
    return P[here - 12]([d, [x[1], x[0][0], x[0][1]]])

T83(P, here, a):
    d, x = a[0], a[1]
    if len(x[0]):
        if len(x[0][0][2]):
            return P[here + 1]([d, [x[0][0][2][0], x[1]]])
        else:
            return 0
    else:
        return 1

T84(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, [1, x[1]]])
    v4 = x[0][v3]
    return P[here + 12]([d, P[here + 6]([d, [[x[1], x[0], v4], P[here + 9]([d, len(x[1])])]])])

T85(P, here, a):
    d, x = a[0], a[1]
    if (x[0][0][x[1]] = 1):
        if (x[0][1][x[1]] = x[0][2]):
            return 0
        else:
            return 1
    else:
        return 0

T86(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here - 347]([d, v3])
    return P[here + 35]([d, [x, v4]])

T87(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = v3[0]
    v5 = (v4 * v4)
    v6 = P[here + 13]([d, v5])
    v7 = P[here + 23]([d, [[v4, v6], v6]])
    v8 = P[here + 31]([d, [[v6], v7]])
    v9 = P[here + 19]([d, [[v4, v3[1]], v6]])
    v10 = P[here + 19]([d, [[v4, v3[2]], v6]])
    v11 = P[here + 16]([d, [v5, 1]])
    return [v5, [v5, v8], v11, v9, v10, [], [], 0, 2, v5]

T88(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0]
    v4 = P[here + 1]([d, v3])
    return [
        v3,
        P[here + 4]([d, [[x, v3, v4, 1], v4]]),
        P[here + 4]([d, [[x, v3, v4, (1 + (v3 * v3))], v4]])
    ]

T89(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [[x[0][0], (x[0][3] + (x[0][1] * x[1]))], x[0][2]]])

T90(P, here, a):
    d, x = a[0], a[1]
    return x[0][0][(x[0][1] + x[1])]

T91(P, here, a):
    d, x = a[0], a[1]
    v3 = (x[1] div x[0][0])
    v4 = (x[1] mod x[0][0])
    return ((2 * (v3 = v4)) + x[0][1][v3][v4])

T92(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [[x[0][0], (x[1] div x[0][0]), (x[1] mod x[0][0])], x[0][1]]])

T93(P, here, a):
    d, x = a[0], a[1]
    v3 = (x[1] div x[0][0])
    v4 = (x[1] mod x[0][0])
    return add(
        (if (v4 = x[0][1]) then x[0][2] else (if (v4 = x[0][2]) then x[0][1] else v4)),
        mul(
            x[0][0],
            (if (v3 = x[0][1]) then x[0][2] else (if (v3 = x[0][2]) then x[0][1] else v3))
        )
    )

T94(P, here, a):
    d, x = a[0], a[1]
    if (len(x[1]) = 0):
        return [0]
    else:
        return P[here + 1]([d, x])

T95(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][0]
    v4 = P[here + 1]([d, v3])
    v5 = P[here + 4]([d, [[v3, x[1][0]], v4]])
    v6 = x[1][1][1]
    v7 = P[here + 8]([d, [[v3, v4], v6]])
    v8 = concat(P[here + 12]([d, [[1], v5]]), [len(v6)])
    return P[here + 15]([d, [[], v7, v8]])

T96(P, here, a):
    d, x = a[0], a[1]
    return (x[0][1][(x[1] + (x[0][0] * x[1]))] div x[0][0])

T97(P, here, a):
    d, x = a[0], a[1]
    return P[here - 7]([d, [[x[0][0], x[1]], x[0][1]]])

T98(P, here, a):
    d, x = a[0], a[1]
    return P[here - 6]([d, [x[1], x[2]]])

T99(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = primitive(5, v3[0])
    v5 = P[here + 3]([d, [v3[0][0], v3[0]]])
    return P[here + 4]([d, [x, v3, v5, v4]])

T100(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = primitive(4, v3[3])
    v5 = P[here + 102]([d, [concat(v4, [0]), v3[2][0]]])
    v6 = P[here + 49]([d, [v5, x[2]]])
    return [
        P[here + 93]([d, [[v6[0], v6[1]], x[1]]]),
        v6[2],
        P[here + 106]([d, [x[5], v3[0], v5, len(v3[1][1]), len(v6[1])]]),
        v6[0],
        ((v3[0] + 1) - ((len(v3[1][1]) div len(v6[1])) = 1))
    ]

T101(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 72]([d, [x[2], x[5]]])
    if v3:
        v4 = x[5][(v3 - 1)][0]
    else:
        v4 = P[here + 81]([d, x[0]])
    v5 = P[here + 48]([d, [v4, x[2]]])
    v6 = P[here + 84]([d, [x[6], v5, x[2], v4]])
    v7 = P[here + 48]([d, [v6, x[2]]])
    return [v3, v5, v7, P[here + 92]([d, [[v7[0], v7[1]], x[1]]])]

T102(P, here, a):
    d, x = a[0], a[1]
    if (x[0] < 25):
        return [0]
    else:
        v3 = primitive(5, x[1])
        v4 = P[here + 109]([d, [v3, x[0]]])
        if v4:
            return [0]
        else:
            v5 = primitive(6, x[1])
            if (v5[0] = 1):
                return v5
            else:
                return [0]

T103(P, here, a):
    d, x = a[0], a[1]
    if x[2][0]:
        if (1 < x[2][3]):
            return P[here + 5]([d, [x[0], x[1], x[2]]])
        else:
            return P[here + 22]([d, [x[0], x[1], x[2]]])
    else:
        return P[here + 1]([d, [x[0], x[1][1], x[1][2], x[3]]])

T104(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 114]([d, [0, x[0][1][1], x[1], x[3], x[0][0]]])
    v4 = P[here + 149]([d, [x[0][1], x[1]]])
    return P[here + 1]([d, [[x[0], v4, x[2]], v3]])

T105(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 399]([d, x])
    return P[here + 194]([d, P[here + 200]([d, [0, v3, []]])])

T106(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 96]([d, [x[0][0][4], x[1][1]]])
    return [
        x[1][1],
        P[here - 1000006](
            [
                d,
                [
                    x[0][0][0],
                    x[0][1],
                    x[0][0][2],
                    x[0][0][3],
                    v3,
                    x[0][2],
                    x[0][0][6],
                    x[0][0][7],
                    x[0][0][8],
                    x[0][0][9]
                ]
            ]
        )
    ]

T107(P, here, a):
    d, x = a[0], a[1]
    if len(x[2][1]):
        v3 = P[here + 173]([d, [x[2][0], x[2][1][0]]])
        if len(x[1]):
            v4 = P[here + 173]([d, [P[here + 177]([d, x[1][0]]), v3]])
            return [
                x[1][0],
                [x[1][1][0], P[here + 189]([d, [concat(x[1][1][1], [v4]), x[2][1][1][1]]])]
            ]
        else:
            return [v3, x[2][1][1]]
    else:
        return x[1]

T108(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[2][4], x[1][3], x[2][1], x[2][3], x[0][0]]])
    v4 = P[here + 408]([d, [[x[0][0], v3[2]], x[0][1][1]]])
    v5 = P[here + 209]([d, x[2][3]])
    v6 = P[here + 110]([d, [0, v4, v3[0], v5, (x[0][0] * x[0][0])]])
    v7 = P[here + 417]([d, [[x[0][0], v3[3]], v6]])
    v8 = P[here + 420]([d, [0, v3[2]]])
    v9 = P[here + 12]([d, [[x[0][0], v3[3]], [(x[0][0] * x[0][0]), v4], v3[0], v8]])
    v10 = P[here + 13]([d, [x[1][2], x[1][4], x[2][1], x[2][2], x[2][3], v3[1], x[0][0], v3[3]]])
    return P[here - 3]([d, [[x[0], v9, v10], v7]])

T109(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0], x[1], x[2], x[3]]])
    v4 = P[here + 73]([d, (x[4] * x[4])])
    v5 = P[here + 73]([d, x[4]])
    v6 = [v3, x[4], x[3]]
    return [P[here + 401]([d, [v6, v4]]), P[here + 404]([d, [v6, v4]]), v4, v5]

T110(P, here, a):
    d, x = a[0], a[1]
    return P[here + 92](
        [
            d,
            [
                concat(
                    P[here + 397]([d, [0, x[0]]]),
                    [concat(P[here + 198]([d, [x[3], [x[2]]]]), [[0]])]
                ),
                x[1]
            ]
        ]
    )

T111(P, here, a):
    d, x = a[0], a[1]
    return concat(x[1], [[1]])

T112(P, here, a):
    d, x = a[0], a[1]
    return P[here + 202]([d, x])[0]

T113(P, here, a):
    d, x = a[0], a[1]
    return P[here + 201]([d, x])[1]

T114(P, here, a):
    d, x = a[0], a[1]
    return P[here + 405]([d, [[x[0][0], x[1]], x[0][1]]])

T115(P, here, a):
    d, x = a[0], a[1]
    return ((x[0][1][(x[1] div x[0][0])] * x[0][0]) + x[0][1][(x[1] mod x[0][0])])

T116(P, here, a):
    d, x = a[0], a[1]
    return P[here + 406]([d, [[x[0][0], x[1]], x[0][1]]])

T117(P, here, a):
    d, x = a[0], a[1]
    return (x[0][1][(x[0][0] * x[1])] div x[0][0])

T118(P, here, a):
    d, x = a[0], a[1]
    return [x[1][0], P[here - 2]([d, [x[0], x[1][1]]])]

T119(P, here, a):
    d, x = a[0], a[1]
    return 1

T120(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 29]([d, [x[2], x[3]]])
    v4 = P[here + 133]([d, [x[1], v3[2]]])
    v5 = P[here + 411]([d, [x[0], v4[1]]])
    return P[here + 200]([d, [x[0][0], v5]])

T121(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 204]([d, [x[2], x[3]]])
    v4 = x[0][x[1]]
    v5 = P[here + 207](
        [d, [x[5], x[6], x[4], v3, (if (v4[2] < v3) then v4[2] else v3), v4[3], x[7]]]
    )
    return P[here + 213]([d, [x[0], x[1], v5]])

T122(P, here, a):
    d, x = a[0], a[1]
    return [P[here + 412]([d, [[x[0], x[1]], x[0][6]]]), x[0][3], x[0][4], x[0][5]]

T123(P, here, a):
    d, x = a[0], a[1]
    return P[here + 208]([d, [[x[0][0], x[0][1], x[1]], x[0][0][6]]])

T124(P, here, a):
    d, x = a[0], a[1]
    return (((x[0][0][2] - x[0][1]) - 1) < x[0][0][0][((x[0][2] * x[0][0][1]) + x[1])])

T125(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0], x[1][1], x[1][2], x[2][1], x[2][2], x[2][4]]])

T126(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    return P[here + 15]([d, v3])

T127(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 22]([d, [x[1], x[0][2]]])
    v4 = P[here + 55]([d, len(v3[1])])
    v5 = P[here + 55]([d, x[3]])
    v6 = P[here + 410]([d, [[v3[0], v3[1], x[5], v4, v5], x[0][1][1]]])
    v7 = P[here + 6]([d, x[3]])
    v8 = P[here + 232]([d, [[x[0][0], x[3]], v6, v7]])
    v9 = P[here + 7]([d, [x[0][0], v8]])
    v10 = P[here + 410]([d, [[v3[0], v3[1], x[5], v4, v5], v9[1]]])
    v11 = P[here + 8]([d, [[v9[0], x[0][1][1][0]], x[0][1][1]]])
    v12 = P[here + 46]([d, [x[0][2], x[2]]])
    v13 = P[here + 305]([d, [0, v3[0]]])
    v14 = P[here + 416]([d, [[x[5], v3[0], x[0][2], v5, (x[3] < (2 * x[4]))], x[0][1][1][0]]])
    v15 = P[here + 13]([d, [x[3], x[4], v10, v12, v13, v14]])
    v16 = P[here + 12]([d, [v9[0], x[0][2]]])
    return [[x[0], v9[0], x[2], v15, v16], v11]

T128(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [[x[0][0], x[0][1]], x[1]]])
    return [x[1], P[here + 412]([d, [[x[0][2], v3, x[0][3], x[0][4]], x[0][4]]])]

T129(P, here, a):
    d, x = a[0], a[1]
    return P[here + 73]([d, [x[0][0], P[here + 73]([d, [x[1], x[0][1]]])]])

T130(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 211]([d, [[x[0][0], x[0][1], x[0][2], x[1]], x[0][3]]])
    return v3[0]

T131(P, here, a):
    d, x = a[0], a[1]
    return P[here + 213]([d, [[x[0][0], x[0][1], x[0][3], x[1]], x[0][2]]])

T132(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 205]([d, [x[0][2], x[0][0][x[1]][0]]])
    v4 = P[here + 205]([d, [x[0][3], x[0][0][x[0][1][x[1]]][0]]])
    return (v3 = v4)

T133(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 175]([d, [x, 1]])
    return P[here + 214]([d, [x, v3]])

T134(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 275]([d, x])
    v4 = primitive(0, [v3, []])
    return [v3, v4]

T135(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 294]([d, [x[0][0], x[1]]])
    if len(v3):
        return [x[0][1], v3[0]]
    else:
        return [x[0][1]]

T136(P, here, a):
    d, x = a[0], a[1]
    v3 = primitive(1, x)
    if v3:
        return 0
    else:
        return 1

T137(P, here, a):
    d, x = a[0], a[1]
    if x[0][2][x[1]]:
        return P[here + 409]([d, [[x[0][0][x[0][1][x[1]]][0], x[0][4]], x[0][3]]])
    else:
        return []

T138(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 199]([d, [x[1], x[0][0]]])
    if x[0][1]:
        return (1 - v3)
    else:
        return v3

T139(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 298]([d, x])
    return (P[here + 360]([d, v3[1]]) = 0)

T140(P, here, a):
    d, x = a[0], a[1]
    return [x[0], x[2], x[3], (if (x[0] < (2 * x[1])) then (x[0] - x[1]) else x[1]), x[4], x[5]]

T141(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 408]([d, x])
    return P[here + 158]([d, P[here + 164]([d, [0, v3, []]])])

T142(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 60]([d, [x[0][0][4], x[1]]])
    return [
        x[1],
        if_value(
            x[0][4],
            P[here - 1000041](
                [
                    d,
                    [
                        [
                            x[0][0][0],
                            x[0][1],
                            x[0][0][2],
                            x[0][0][3],
                            v3,
                            x[0][2],
                            x[0][0][6],
                            x[0][0][7],
                            x[0][0][8],
                            x[0][0][9]
                        ],
                        x[0][3]
                    ]
                ]
            ),
            P[here - 1000042](
                [
                    d,
                    [
                        x[0][0][0],
                        x[0][1],
                        x[0][0][2],
                        x[0][0][3],
                        v3,
                        x[0][2],
                        x[0][0][6],
                        x[0][0][7],
                        x[0][0][8],
                        x[0][0][9]
                    ]
                ]
            )
        )
    ]

T143(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 5]([d, len(x[0])])
    v4 = P[here + 8]([d, [[x[0], x[1], len(x[0])], v3]])
    v5 = P[here + 11]([d, [v4, v3]])
    v6 = P[here + 14]([d, [[x[1], v5], v3]])
    v7 = P[here + 17]([d, [[x[1], v5, v6], v3]])
    return [v7, v6, v5]

T144(P, here, a):
    d, x = a[0], a[1]
    if x[0][1][x[1]]:
        return x[0][0][x[1]]
    else:
        return x[0][2]

T145(P, here, a):
    d, x = a[0], a[1]
    return P[here + 18]([d, [x[0][x[1]], x[0]]])

T146(P, here, a):
    d, x = a[0], a[1]
    if x[0][0][x[1]]:
        return (x[0][1][x[1]] = x[1])
    else:
        return 0

T147(P, here, a):
    d, x = a[0], a[1]
    if x[0][0][x[1]]:
        return P[here + 16]([d, [x[0][1][x[1]], x[0][2]]])
    else:
        return len(x[0][2])

T148(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 9]([d, [x[0][0], x[0][1][x[1]]]])])

T149(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 11]([d, [x[0][0], x[0][1][x[1]]]])])

T150(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 13]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T151(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 15]([d, [x[0][0], x[0][1][x[1]]]])])

T152(P, here, a):
    d, x = a[0], a[1]
    return P[here + 5]([d, [1, P[here + 2]([d, [x[0], x[1]]])]])

T153(P, here, a):
    d, x = a[0], a[1]
    return (len(P[here - 25]([d, [x[1][0], x[0]]])[1]) = 1)

T154(P, here, a):
    d, x = a[0], a[1]
    if len(x[0]):
        if len(x[0][0][2]):
            if P[here + 2]([d, [[x[0][0][2][0], x[1][2], x[2]], P[here + 5]([d, len(x[2])])]]):
                return x[0][0][2][0]
            else:
                return x[3]
        else:
            return x[3]
    else:
        return x[3]

T155(P, here, a):
    d, x = a[0], a[1]
    if x[0][2][x[1]]:
        return (x[0][0][x[1]] = x[0][0][x[0][1][x[1]]])
    else:
        return 1

T156(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, len(x[1]), 0, 1]])

T157(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        if P[here - 3]([d, [x[0][0], x[0][1][x[1]]]]):
            return 1
        else:
            return 0
    else:
        return 0

T158(P, here, a):
    d, x = a[0], a[1]
    return [len(x[0][1]), P[here + 2]([d, [x[0], x[1][1]]])]

T159(P, here, a):
    d, x = a[0], a[1]
    return P[here + 4]([d, [x[0][0], P[here + 4]([d, [x[1], x[0][1]]])]])

T160(P, here, a):
    d, x = a[0], a[1]
    return at(
        P[here + 2](
            [
                d,
                [
                    [
                        x[1],
                        ((x[3] div x[4]) = 1),
                        [
                            x[2],
                            (x[3] div x[4]),
                            (x[0][x[1]][2] - (x[0][x[1]][2] - (x[3] div x[4]))),
                            x[0][x[1]][3]
                        ],
                        [
                            x[0][x[1]][0],
                            x[4],
                            (x[0][x[1]][2] - (x[0][x[1]][2] - x[4])),
                            x[0][x[1]][3]
                        ]
                    ],
                    x[0],
                    [0, []]
                ]
            ]
        ),
        1
    )

T161(P, here, a):
    d, x = a[0], a[1]
    return [
        (x[1][0] + 1),
        if_value(
            (x[1][0] = x[0][0]),
            if_value(
                x[0][1],
                concat(x[1][1], [x[0][3]]),
                concat(x[1][1], [x[0][2], x[0][3]])
            ),
            concat(x[1][1], [x[2]])
        )
    ]

T162(P, here, a):
    d, x = a[0], a[1]
    return P[here - 3]([d, [x[0][0], x[2], x[0][1][x[1]]]])

T163(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[1]])
    v4 = P[here + 4]([d, [x[0], x[1], (24953 * v3[0])]])
    return (x[0] < (v4 + 1))

T164(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, (x + 4), 0, [0, 1]]])

T165(P, here, a):
    d, x = a[0], a[1]
    if (x[0] < (2 * x[2][1])):
        return x[2]
    else:
        return [(x[2][0] + 1), (2 * x[2][1])]

T166(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [(x[0] + 1), x[1], x[2], 1]])

T167(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        return P[here](
            [
                d,
                [
                    x[0],
                    (if (x[0] < (x[1] * x[1])) then x[0] else (x[1] * x[1])),
                    (x[2] div 2),
                    if_value(
                        (x[2] mod 2),
                        (if (x[0] < (x[3] * x[1])) then x[0] else (x[3] * x[1])),
                        x[3]
                    )
                ]
            ]
        )
    else:
        return x[3]

T168(P, here, a):
    d, x = a[0], a[1]
    return P[here - 10]([d, [x[2], P[here + 1]([d, x[1]])]])

T169(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, P[here + 6]([d, x])])

T170(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 5]([d, x])
    v4 = primitive(2, [x[0][0], v3, [x[0][0], [P[here + 1]([d, x[0][0]])]]])
    return P[here + 14]([d, [x[0][0], v4]])

T171(P, here, a):
    d, x = a[0], a[1]
    if (x[0][0][x[1]] = x[1]):
        return x[0][0][x[0][1][x[1]]]
    else:
        return x[1]

T172(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 4]([d, (x[0][0] + x[0][0])])
    return [(x[0][0] + x[0][0]), P[here + 1]([d, [[x[0][0], x[1], v3], x[0][1]]])]

T173(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [[x[0][0], x[0][1], x[1]], x[0][2]]])

T174(P, here, a):
    d, x = a[0], a[1]
    if (x[1] < x[0][0]):
        return x[0][2][x[1]]
    else:
        return (x[0][0] + P[here - 9]([d, [[x[0][1], x[0][2]], (x[1] - x[0][0])]]))

T175(P, here, a):
    d, x = a[0], a[1]
    return P[here - 200]([d, [x[0][0], x[2], x[0][1][x[1]]]])

T176(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, (x[0][2] + 1), 0, [0, 0]]])

T177(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 5](
        [
            d,
            [
                x[0][0][0][(x[0][1] div x[0][0][1])][(x[0][0][2] - x[1])],
                x[0][0][0][(x[0][1] mod x[0][0][1])][(x[0][0][2] - x[1])]
            ]
        ]
    )
    return [((2 * x[2][0]) + v3), (if ((x[2][1] = x[1]) * v3) then (x[1] + 1) else x[2][1])]

T178(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, x, 0, 1]])

T179(P, here, a):
    d, x = a[0], a[1]
    return (x[2] * (x[1] + 1))

T180(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, x[1], 0, 1]])

T181(P, here, a):
    d, x = a[0], a[1]
    return ((x[2] * (x[0][0] - x[1])) div (x[1] + 1))

T182(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, x[2], 0, []]])

T183(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 208]([d, [x[0], x[1]]])])

T184(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 209]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T185(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, len(x[0]), 0, []]])

T186(P, here, a):
    d, x = a[0], a[1]
    if (x[1] = x[0][1]):
        return P[here - 40]([d, [x[2], x[0][2]]])
    else:
        return concat(x[2], [x[0][0][x[1]]])

T187(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        return 1
    else:
        if P[here + 1]([d, [x[0][0], x[0][1][x[1]]]]):
            return 1
        else:
            return 0

T188(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 212]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T189(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        if P[here - 214]([d, [x[0][0], x[0][1][x[1]]]]):
            return 1
        else:
            return 0
    else:
        return 0

T190(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, P[here + 9]([d, ((x[0] * x[0]) * x[0])])]])

T191(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1](
        [
            d,
            [
                [
                    (x[1] div (x[0][0] * x[0][0])),
                    ((x[1] div x[0][0]) mod x[0][0]),
                    (x[1] mod x[0][0]),
                    mul(
                        mul(
                            mul(
                                sub(
                                    1,
                                    eq(
                                        (x[1] div (x[0][0] * x[0][0])),
                                        ((x[1] div x[0][0]) mod x[0][0])
                                    )
                                ),
                                (1 - ((x[1] div (x[0][0] * x[0][0])) = (x[1] mod x[0][0])))
                            ),
                            (1 - (((x[1] div x[0][0]) mod x[0][0]) = (x[1] mod x[0][0])))
                        ),
                        mul(
                            eq(
                                x[0][1][(x[1] div (x[0][0] * x[0][0]))],
                                x[0][1][((x[1] div x[0][0]) mod x[0][0])]
                            ),
                            eq(
                                x[0][1][((x[1] div x[0][0]) mod x[0][0])],
                                x[0][1][(x[1] mod x[0][0])]
                            )
                        )
                    )
                ],
                P[here + 5]([d, x[0][0]])
            ]
        ]
    )

T192(P, here, a):
    d, x = a[0], a[1]
    if x[0][3]:
        if (x[1] = x[0][0]):
            return x[0][2]
        else:
            if (x[1] = x[0][2]):
                return x[0][1]
            else:
                if (x[1] = x[0][1]):
                    return x[0][0]
                else:
                    return x[1]
    else:
        return x[1]

T193(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0][0], x[1]]])
    v4 = P[here + 18]([d, [(x[0][0] + x[0][1]), v3]])
    v5 = P[here + 31]([d, [((x[0][0] + x[0][1]) + x[0][1]), v4]])
    v6 = P[here + 31]([d, [x[0][1], x[2]]])
    v7 = primitive(2, [(x[0][0] + x[0][1]), v5, v6])
    return P[here + 38](
        [d, [[x[0][0], [P[here + 32]([d, x[0][0]]), P[here + 32]([d, x[0][1]])]], v7]]
    )

T194(P, here, a):
    d, x = a[0], a[1]
    return [P[here + 13]([d, x]), x[1][1]]

T195(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 10]([d, [x[0][0], x[0][1][x[1]]]])])

T196(P, here, a):
    d, x = a[0], a[1]
    return [P[here + 1]([d, [x[1], x[0][1][0]]]), P[here + 5]([d, [[x[0][0], x[1]], x[0][1][1]]])]

T197(P, here, a):
    d, x = a[0], a[1]
    return (x[0][1][(x[0][0] + x[1])] - x[0][0])

T198(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [0, x[1]]])
    v4 = P[here + 5]([d, [x[0], v3]])
    return P[here + 12]([d, [x[0], v4]])

T199(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 295]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T200(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 400]([d, [x[0][0], x[0][1][x[1]]]])])

T201(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 398]([d, [x[0][0], x[0][1][x[1]]]])])

T202(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 402]([d, [x[0][0], x[0][1][x[1]]]])])

T203(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 404]([d, [x[0][0], x[0][1][x[1]]]])])

T204(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 406]([d, [x[0][0], x[0][1][x[1]]]])])

T205(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 407]([d, [x[0][0], x[0][1][x[1]]]])])

T206(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 409]([d, [x[0][0], x[0][1][x[1]]]])])

T207(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 411]([d, [x[0][0], x[0][1][x[1]]]])])

T208(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 417]([d, [x[0][0], x[0][1][x[1]]]])])

T209(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 413]([d, [x[0][0], x[0][1][x[1]]]])])

T210(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 412]([d, [x[0][0], x[0][1][x[1]]]])])

T211(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 408]([d, [x[0][0], x[0][1][x[1]]]])])

T212(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 410]([d, [x[0][0], x[0][1][x[1]]]])])

T213(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 52]([d, [x[1][0], P[here + 112]([d, [0, x[1][5]]])]])
    v4 = [
        x[0][0],
        x[1][0],
        v3,
        x[1][1],
        [x[0][0], [P[here - 1999714]([d, x[0][0]]), P[here - 1999714]([d, x[1][0]])]],
        P[here - 1999714]([d, x[1][0]]),
        P[here - 1999714]([d, x[0][0]])
    ]
    v5 = P[here + 127]([d, [v4]])
    v6 = P[here + 245]([d, [[v4[0], v4[1]], v4[3], v5, v3]])
    if v6[3]:
        return P[here + 380]([d, [x[0], v4[1], v5, v6[1], v3]])
    else:
        return P[here + 1]([d, [x[0], x[1], v5, v6, v3]])

T214(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 2]([d, [[v3, 0, [], []], []]])
    return P[here + 7]([d, [x, v4[0], v4[1]]])

T215(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 1999898]([d, [len(x[2][0]), P[here - 1999897]([d, [len(x[2][0]), x[3][1]]])]])
    v4 = P[here - 1999898]([d, [len(x[2][0]), P[here - 1999897]([d, [len(x[2][0]), x[3][0]]])]])
    v5 = P[here - 1999862]([d, [len(x[2][0]), 1]])
    return [x[0][3], x[0][4], x[2], v3, v4, v5, len(x[2][0]), len(x[2])]

T216(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    if v3[0]:
        if v3[1]:
            v4 = P[here - 2000002]([d, v3[2]])
        else:
            v4 = P[here - 2000003]([d, v3[2]])
        return P[here]([d, [v3[3], v4]])
    else:
        return v3[1]

T217(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0]
    v4 = v3[1]
    v5 = v3[0]
    v6 = v5[7]
    v7 = ((4 * v6) * v6)
    if (v4 = 0):
        v8 = v3[2]
    else:
        if (v4 < (v7 + 1)):
            v8 = concat(v3[2], [x[1]])
        else:
            v8 = v3[2]
    if (v4 < (v7 + 1)):
        v9 = v3[3]
    else:
        v9 = concat(v3[3], [x[1]])
    v10 = [v5, (v4 + 1), v8, v9]
    if (v4 < v7):
        return [1, 0, P[here + 1]([d, [v5, 3, (v4 div (2 * v6)), (v4 mod (2 * v6))]]), v10]
    else:
        if (v4 < (v7 + (v6 * v6))):
            return [
                1,
                0,
                P[here + 1]([d, [v5, 4, ((v4 - v7) div v6), (v6 + ((v4 - v7) mod v6))]]),
                v10
            ]
        else:
            return [0, [v8, v9]]

T218(P, here, a):
    d, x = a[0], a[1]
    return P[here + 2](
        [
            d,
            [
                x[0][x[1]],
                P[here + 1]([d, [x[0], x[2]]]),
                P[here + 1]([d, [x[0], x[3]]]),
                x[0][5],
                x[0][6]
            ]
        ]
    )

T219(P, here, a):
    d, x = a[0], a[1]
    if (x[1] < x[0][7]):
        return P[here - 1999668]([d, [x[0][0], x[0][2][x[1]]]])
    else:
        return P[here - 1999668]([d, [x[0][1], x[0][2][(x[1] - x[0][7])]]])

T220(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 1999870]([d, [x[2], x[1]]])
    v4 = P[here - 1999886]([d, [v3, x[2]]])
    v5 = P[here - 1999886]([d, [v3, x[1]]])
    return [x[4], x[0], x[3], v4, v5, [], [], 0, 2, x[4]]

T221(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 1999999]([d, x[0][0]])
    v4 = P[here + 1]([d, x])
    return P[here - 1999719]([d, [[x[0][0][0], v3[2], v3[1], v3[0]], v4]])

T222(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 3]([d, x])
    v4 = P[here - 1999723]([d, (len(x[0][2][0]) * len(x[0][2]))])
    v5 = P[here + 11]([d, [[x, v4, v3[0]], v3[1]]])
    return P[here + 2]([d, [[], v5]])

T223(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 99990]([d, [x[0][0], x[1], x[0][2]]])
    return [x[0][1], v3]

T224(P, here, a):
    d, x = a[0], a[1]
    return P[here - 1999731]([d, P[here + 12]([d, [0, P[here - 1999874]([d, [x[0], x[1]]]), []]])])

T225(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, x[0]])

T226(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 19]([d, [len(x[2][0]), x[3][0]]])
    v4 = P[here + 19]([d, [len(x[2][0]), x[3][1]]])
    v5 = P[here + 987]([d, [v3, v4]])
    v6 = P[here + 19]([d, [len(x[2][0]), v5]])
    v7 = P[here + 1]([d, [[v6, x[3][0]], 0, [P[here - 1999727]([d, len(x[2][0])])]]])
    return [v5, v7]

T227(P, here, a):
    d, x = a[0], a[1]
    if (x[1] < len(x[2])):
        return P[here]([d, [x[0], (x[1] + 1), P[here + 1]([d, [x[0], x[1], x[2]]])]])
    else:
        return x[2]

T228(P, here, a):
    d, x = a[0], a[1]
    return P[here + 11]([d, [[x[0], x[2][x[1]]], x[0][1], x[2]]])

T229(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 1999743]([d, [x[0][1], x[2]]])
    if P[here + 13]([d, [[x[0][0][0], v3], x[1]]]):
        return x[1]
    else:
        return concat(x[1], [v3])

T230(P, here, a):
    d, x = a[0], a[1]
    return primitive(1, [x[0][0], P[here - 1999744]([d, [x[0][1], P[here + 22]([d, x[1]])]])])

T231(P, here, a):
    d, x = a[0], a[1]
    if len(x[2][1]):
        v3 = P[here - 1999745]([d, [x[2][0], x[2][1][0]]])
        if len(x[1]):
            v4 = P[here - 1999745]([d, [P[here + 21]([d, x[1][0]]), v3]])
            return [
                x[1][0],
                [
                    x[1][1][0],
                    P[here - 1999881]([d, [concat(x[1][1][1], [v4]), x[2][1][1][1]]])
                ]
            ]
        else:
            return [v3, x[2][1][1]]
    else:
        return x[1]

T232(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 12]([d, [x[0][0], x[0][1][x[1]]]])])

T233(P, here, a):
    d, x = a[0], a[1]
    return P[here - 7]([d, [x[0][0], x[2], x[0][1][x[1]]]])

T234(P, here, a):
    d, x = a[0], a[1]
    return P[here - 12]([d, [x[0][0], x[2], x[0][1][x[1]]]])

T235(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        return 1
    else:
        if P[here - 14]([d, [x[0][0], x[0][1][x[1]]]]):
            return 1
        else:
            return 0

T236(P, here, a):
    d, x = a[0], a[1]
    return ((x[1] + x[0]) mod (x[0] + 1))

T237(P, here, a):
    d, x = a[0], a[1]
    v3 = ((((x[0][1] + 1) div 2) - 1) + (((x[0][1] + 1) div 2) mod 2))
    v4 = P[here + 1]([d, v3])
    v5 = P[here + 37]([d, [x[0], P[here + 4]([d, [[2, 3, 0, x[0][1]], v4]])]])
    v6 = P[here + 37]([d, [x[0], P[here + 4]([d, [[1, (v3 + 1), 0, x[0][1]], v4]])]])
    v7 = P[here + 8]([d, [v5, v6]])
    v8 = P[here + 9]([d, [v7, v7]])
    v9 = P[here + 25]([d, [x[0][2], x[0][6]]])
    return P[here + 29]([d, [[x[0], v4, [v7, v8], v9], x[0][5]]])

T238(P, here, a):
    d, x = a[0], a[1]
    if (x[1] = 0):
        return 0
    else:
        if (x[1] = 1):
            return x[0][0]
        else:
            return (x[0][1] + (((x[0][2] + x[1]) - 2) mod x[0][3]))

T239(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1](
        [
            d,
            [
                P[here + 1]([d, [P[here + 1]([d, [x[1], x[0]]]), P[here + 5]([d, x[1]])]]),
                P[here + 5]([d, x[0]])
            ]
        ]
    )

T240(P, here, a):
    d, x = a[0], a[1]
    return (x[0][x[1]] = 0)

T241(P, here, a):
    d, x = a[0], a[1]
    if (x[1] < 3):
        if (x[1] = 0):
            v3 = x[0][0][6]
        else:
            if (x[1] = 1):
                v3 = x[0][2][0]
            else:
                v3 = x[0][2][1]
    else:
        v3 = P[here + 5](
            [
                d,
                [
                    x[0][0],
                    P[here - 28]([d, [[x[1], 3, (x[1] - 2), (x[0][0][1] - 3)], x[0][1]]])
                ]
            ]
        )
        v3 = P[here - 24]([d, [x[0][2][0], v3]])
    return P[here + 1]([d, [v3, x[0][3]]])

T242(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[1], x[0][5]]])
    v4 = P[here + 9]([d, [[x[0][2], v3], x[0][6]]])
    v5 = P[here + 13]([d, [[x[0][0], x[0][1]], x[0][3], v4]])
    return P[here + 70](
        [
            d,
            [
                [
                    x[0][0],
                    P[here + 80]([d, [[x[0][0], x[0][1]], v5]]),
                    P[here + 80]([d, [[x[0][0], x[0][1]], P[here + 66]([d, [x[0][5], v5]])]]),
                    x[0][4]
                ],
                v3
            ]
        ]
    )

T243(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[1], x[0]]])
    if (v3 < len(x[0])):
        return x[0][((v3 + 1) mod len(x[0]))]
    else:
        return x[1]

T244(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][0][x[1]]
    if (v3 < len(x[0][1])):
        return (x[0][1][v3] = v3)
    else:
        return 0

T245(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0][0], x[1]]])
    v4 = P[here + 14]([d, [(x[0][0] + x[0][1]), v3]])
    v5 = primitive(0, [v4, x[2]])
    return P[here + 21](
        [d, [[x[0][0], [P[here + 15]([d, x[0][0]]), P[here + 15]([d, x[0][1]])]], v5]]
    )

T246(P, here, a):
    d, x = a[0], a[1]
    return [x[1][0], x[0]]

T247(P, here, a):
    d, x = a[0], a[1]
    v3 = primitive(3, [x[0][1], x[0][2], P[here - 20]([d, [x[0][3][1][0], x[1], x[0][0]]])])
    return P[here + 1]([d, [x[0][3], v3[0]]])[0]

T248(P, here, a):
    d, x = a[0], a[1]
    return P[here - 21]([d, [(x[0][0] + x[0][1]), P[here - 34]([d, [x[0][0], x[1]]])]])

T249(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0], x[1]]])
    v4 = P[here + 42]([d, [x[0], v3, x[2][1]]])
    v5 = P[here + 75]([d, [[x[3], x[0][1]], P[here + 79]([d, x[0][0]])]])
    v6 = P[here + 42]([d, [x[0], x[1], v5]])
    v7 = P[here + 82]([d, [x[2][0], v4]])
    v8 = P[here + 97]([d, [len(x[2][0]), v7]])
    return [P[here + 82]([d, [x[2][0], v3]]), v7, P[here + 82]([d, [x[2][0], v6]]), v8]

T250(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 8](
        [d, [[x[0][1], x[0][0]], P[here + 1]([d, [0, x[1]]]), P[here + 5]([d, x[0][1]])]]
    )
    return P[here + 1]([d, [0, v3]])

T251(P, here, a):
    d, x = a[0], a[1]
    return [x[1][1], x[1][0]]

T252(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][0][x[1]]
    if v3:
        return (v3 < x[0][1])
    else:
        return 0

T253(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [[x[1][0], x[0]], P[here + 5]([d, len(x[0])])]])

T254(P, here, a):
    d, x = a[0], a[1]
    return P[here + 4]([d, [x[0][0][x[0][1][x[1]]], x[0][1]]])

T255(P, here, a):
    d, x = a[0], a[1]
    return P[here - 2000379](
        [
            d,
            (let v3 =
                x[0][0]
             in
                (let v4 =
                    x[2][0]
                 in
                    (let v5 =
                        len(v4)
                     in
                        (let v6 =
                            P[here + 79]([d, [v5, x[3]]])
                         in
                            (let v7 =
                                P[here + 48]([d, v5])
                             in
                                (let v8 =
                                    P[here + 48]([d, v3])
                                 in
                                    (let v9 =
                                        P[here + 21]([d, [[x[0][2], x[4], x[2]], v8]])
                                     in
                                        (let v10 =
                                            P[here + 12]([d, [[v6, v9, 0], v8]])
                                         in
                                            (let v11 =
                                                at(
                                                    P[here + 55](
                                                        [
                                                            d,
                                                            [
                                                                P[here + 12](
                                                                    [
                                                                        d,
                                                                        [
                                                                            [
                                                                                v6,
                                                                                v9,
                                                                                (v3 + 1)
                                                                            ],
                                                                            v8
                                                                        ]
                                                                    ]
                                                                ),
                                                                x[0][2]
                                                            ]
                                                        ]
                                                    ),
                                                    2
                                                )
                                             in
                                                (let v12 =
                                                    x[0][5]
                                                 in
                                                    (let v13 =
                                                        P[here + 48]([d, len(v12)])
                                                     in
                                                        (let v14 =
                                                            P[here + 30](
                                                                [
                                                                    d,
                                                                    [
                                                                        [
                                                                            v12,
                                                                            x[0][2],
                                                                            x[4],
                                                                            v4[0],
                                                                            v8
                                                                        ],
                                                                        v13
                                                                    ]
                                                                ]
                                                            )
                                                         in
                                                            (let v15 =
                                                                P[here + 51]([d, [1, v14]])
                                                             in
                                                                (let v16 =
                                                                    [
                                                                        v12,
                                                                        v4,
                                                                        v6,
                                                                        v10,
                                                                        v9,
                                                                        x[4],
                                                                        x[0][2],
                                                                        v7,
                                                                        v5,
                                                                        v3,
                                                                        v8
                                                                    ]
                                                                 in
                                                                    (let v17 =
                                                                        P[here + 36](
                                                                            [d, [v16, v13]]
                                                                        )
                                                                     in
                                                                        (let v18 =
                                                                            P[here + 39](
                                                                                [
                                                                                    d,
                                                                                    [
                                                                                        v16,
                                                                                        v13
                                                                                    ]
                                                                                ]
                                                                            )
                                                                         in
                                                                            (let v19 =
                                                                                [
                                                                                    v11,
                                                                                    x[1],
                                                                                    sub(
                                                                                        at(
                                                                                            at(
                                                                                                v12,
                                                                                                v15
                                                                                            ),
                                                                                            2
                                                                                        ),
                                                                                        sub(
                                                                                            at(
                                                                                                at(
                                                                                                    v12,
                                                                                                    v15
                                                                                                ),
                                                                                                2
                                                                                            ),
                                                                                            at(
                                                                                                x,
                                                                                                1
                                                                                            )
                                                                                        )
                                                                                    ),
                                                                                    at(
                                                                                        at(
                                                                                            v12,
                                                                                            v15
                                                                                        ),
                                                                                        3
                                                                                    )
                                                                                ]
                                                                             in
                                                                                [
                                                                                    x[0][0],
                                                                                    x[0][1],
                                                                                    x[0][2],
                                                                                    x[0][3],
                                                                                    x[0][4],
                                                                                    P[here + 42](
                                                                                        [
                                                                                            d,
                                                                                            [
                                                                                                0,
                                                                                                P[here + 45](
                                                                                                    [
                                                                                                        d,
                                                                                                        [
                                                                                                            concat(
                                                                                                                v17,
                                                                                                                [
                                                                                                                    v19
                                                                                                                ]
                                                                                                            ),
                                                                                                            v18
                                                                                                        ]
                                                                                                    ]
                                                                                                )
                                                                                            ]
                                                                                        ]
                                                                                    ),
                                                                                    [
                                                                                        [
                                                                                            at(
                                                                                                x,
                                                                                                1
                                                                                            ),
                                                                                            at(
                                                                                                x,
                                                                                                4
                                                                                            ),
                                                                                            [
                                                                                                v11
                                                                                            ]
                                                                                        ]
                                                                                    ],
                                                                                    x[0][7],
                                                                                    sub(
                                                                                        at(
                                                                                            at(
                                                                                                x,
                                                                                                0
                                                                                            ),
                                                                                            8
                                                                                        ),
                                                                                        1
                                                                                    ),
                                                                                    x[0][9]
                                                                                ]
                                                                            )
                                                                        )
                                                                    )
                                                                )
                                                            )
                                                        )
                                                    )
                                                )
                                            )
                                        )
                                    )
                                )
                            )
                        )
                    )
                )
            )
        ]
    )

T256(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][0][x[1]][0]
    v4 = P[here + 11]([d, [[v3, x[0][1], 0], x[0][7]]])
    if x[1]:
        v5 = P[here + 11]([d, [[x[0][0][(x[1] - 1)][0], x[0][1], (x[0][8] + 1)], x[0][7]]])
    else:
        v5 = P[here + 11]([d, [[x[0][7], x[0][7], (x[0][8] + 1)], x[0][7]]])
    v6 = P[here + 14]([d, [[v4, x[0][2]], x[0][7]]])
    v7 = len(P[here + 54]([d, [v5, v6]])[1])
    v8 = P[here + 17]([d, [[x[0][5], v3, x[0][3], (x[0][9] + 1)], x[0][10]]])
    return [
        P[here + 54]([d, [v8, x[0][6]]])[2],
        v7,
        (x[0][0][x[1]][2] - (x[0][0][x[1]][2] - v7)),
        x[0][0][x[1]][3]
    ]

T257(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][0][x[1]][0]
    v4 = P[here + 10]([d, [[v3, x[0][1], 0], x[0][7]]])
    if x[1]:
        v5 = P[here + 10]([d, [[x[0][0][(x[1] - 1)][0], x[0][1], (x[0][8] + 1)], x[0][7]]])
    else:
        v5 = P[here + 10]([d, [[x[0][7], x[0][7], (x[0][8] + 1)], x[0][7]]])
    v6 = P[here + 13]([d, [[v4, x[0][2]], x[0][7]]])
    v7 = P[here + 13]([d, [[v4, v4], x[0][7]]])
    v8 = (len(P[here + 53]([d, [v5, v7]])[1]) div len(P[here + 53]([d, [v5, v6]])[1]))
    v9 = P[here + 22]([d, [[x[0][2], v4], x[0][7]]])
    v10 = P[here + 10]([d, [[v9, x[0][4], (x[0][9] + 1)], x[0][10]]])
    return [
        P[here + 53]([d, [v10, x[0][6]]])[2],
        v8,
        (x[0][0][x[1]][2] - (x[0][0][x[1]][2] - v8)),
        x[0][0][x[1]][3]
    ]

T258(P, here, a):
    d, x = a[0], a[1]
    return (x[0][0][x[0][1][x[1]]] + x[0][2])

T259(P, here, a):
    d, x = a[0], a[1]
    return ((x[0][0][x[1]] = x[0][0][0]) * (x[0][1][x[1]] = x[0][1][0]))

T260(P, here, a):
    d, x = a[0], a[1]
    return (((((x[0][0][x[1]] * x[0][3]) + x[0][1][x[1]]) * x[0][3]) + x[0][2][x[1]]) + x[0][3])

T261(P, here, a):
    d, x = a[0], a[1]
    if x[0][0][x[1]]:
        return P[here + 45]([d, [x[1], x[0][2][x[0][1][x[1]]]]])
    else:
        return 0

T262(P, here, a):
    d, x = a[0], a[1]
    return P[here + 20]([d, [[x[0][0], x[0][1], x[1]], len(x[0][0]), x[0][0][x[1]]]])

T263(P, here, a):
    d, x = a[0], a[1]
    if ((x[0][1][x[1]] = x[0][1][x[0][2]]) * (x[0][0][x[1]] < x[2])):
        return x[0][0][x[1]]
    else:
        return x[2]

T264(P, here, a):
    d, x = a[0], a[1]
    return (1 - P[here + 24]([d, [[x[0][0][x[1]][0], x[0][1], x[0][2], x[0][3]], x[0][4]]]))

T265(P, here, a):
    d, x = a[0], a[1]
    return (1 - ((x[0][1][x[1]] * (x[0][0][x[1]] = x[0][0][x[0][3]])) * (1 - (x[0][2][x[1]] = 0))))

T266(P, here, a):
    d, x = a[0], a[1]
    return (1 < x[1][1])

T267(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 13]([d, [x[0][0], x[0][1][x[1]]]])])

T268(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 17]([d, [x[0][0], x[0][1][x[1]]]])])

T269(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 19]([d, [x[0][0], x[0][1][x[1]]]])])

T270(P, here, a):
    d, x = a[0], a[1]
    return P[here - 21]([d, [x[0][0], x[1], x[2]]])

T271(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 23]([d, [x[0][0], x[0][1][x[1]]]])])

T272(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        if P[here - 25]([d, [x[0][0], x[0][1][x[1]]]]):
            return 1
        else:
            return 0
    else:
        return 0

T273(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 37]([d, [x[0][0], x[0][1][x[1]]]])])

T274(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 39]([d, [x[0][0], x[0][1][x[1]]]])])

T275(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 33]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T276(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 4]([d, x])
    v4 = P[here + 12]([d, [x[0][0], v3]])
    v5 = P[here + 101]([d, [x[0], v4]])
    v6 = P[here + 1]([d, [v3, v5]])
    v7 = P[here + 335]([d, [x[0], v4, v6]])
    v8 = P[here + 12]([d, [x[0][0], v7]])
    v9 = P[here + 4]([d, [x[0], v8]])
    v10 = P[here + 12]([d, [x[0][0], v9]])
    v11 = P[here + 25]([d, [v4, v7]])
    return P[here + 435]([d, [v10, v8, v4, v11]])

T277(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 6]([d, [x[0][0], x[0][1][x[1]]]])])

T278(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 97]([d, x])
    v4 = P[here + 2]([d, [[x[0], x[1], v3], (len(v3) - 1), x[0]]])
    return primitive(10, [v4, v4])

T279(P, here, a):
    d, x = a[0], a[1]
    v3 = [x[0][0][0], P[here + 4]([d, [x[0][1][1], x[0][2][x[1]]]])]
    v4 = [x[0][0][0], P[here + 4]([d, [x[0][1][1], x[0][2][(x[1] + 1)]]])]
    v5 = primitive(8, P[here + 7]([d, [x[0][0][0], x[0][2][x[1]]]]))
    v6 = P[here + 14]([d, [v4, P[here + 7]([d, [x[0][0][0], v5]])]])
    if v6:
        return x[2]
    else:
        v7 = P[here + 19]([d, [x[0][0], v3, v4]])
        v8 = primitive(10, [x[2], P[here + 7]([d, [x[0][0][0], v7]])])
        return P[here + 7]([d, [x[0][0][0], v8]])

T280(P, here, a):
    d, x = a[0], a[1]
    return P[here - 3]([d, [x[0][0], x[1], x[2]]])

T281(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0], x[1][1]]])

T282(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        if P[here + 1]([d, [x[0][0], x[0][1][x[1]]]]):
            return 1
        else:
            return 0
    else:
        return 0

T283(P, here, a):
    d, x = a[0], a[1]
    return primitive(1, x)

T284(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[2], x[1][1]]])
    return P[here + 28]([d, [x[0][0], x[2], v3, x[0][1]]])

T285(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, 0, [x[0][1][0]]]])

T286(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [[x[0], x[2][x[1]]], x[0][1], x[2]]])

T287(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 5]([d, [x[0][1], x[2]]])
    if P[here + 1]([d, [[x[0][0][0], v3], x[1]]]):
        return x[1]
    else:
        return concat(x[1], [v3])

T288(P, here, a):
    d, x = a[0], a[1]
    return primitive(1, [x[0][0], P[here + 1]([d, [x[0][1], P[here + 5]([d, x[1]])]])])

T289(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [[x[1], x[2]], x[3]]])
    v4 = P[here + 42]([d, [(x[0] + len(x[2])), v3]])
    v5 = P[here + 42]([d, [len(x[2]), []]])
    return primitive(2, [x[0], v4, v5])

T290(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 4]([d, x])
    return P[here + 30]([d, [x[1], v3]])

T291(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [[x[0][0], x[0][1], x[1]], x[0][1]]])

T292(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0][0], x[0][1], x[0][2], x[1]]])

T293(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 9]([d, x[2]])
    v4 = P[here + 5]([d, [x[2], x[3]]])
    v5 = P[here + 5]([d, [v4, v3]])
    return P[here + 1]([d, [[x[0], v5], x[1]]])

T294(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [len(x[0]), x[1]]])
    return P[here + 5]([d, [x[0], v3]])

T295(P, here, a):
    d, x = a[0], a[1]
    return (x[0] + x[1])

T296(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 30]([d, x[0]])
    v4 = P[here + 30]([d, x[1]])
    v5 = primitive(10, [v3, v3])
    v6 = P[here + 12]([d, [[v3, v4], (x[0][0] * x[0][0]), [v3, [v5]]]])
    return v6[1]

T297(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0][0], x[0][1], x[2][0]]])
    v4 = primitive(10, [v3, v3])
    return [v3, concat(x[2][1], [v4])]

T298(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 23]([d, [x[1], x[2]]])
    if v3:
        return x[1]
    else:
        v4 = primitive(8, x[2])
        v5 = P[here + 16]([d, [x[0][0], v4]])
        v6 = P[here + 28]([d, [x[0][0], P[here + 13]([d, [v5[1], x[1][1]]])]])
        v7 = P[here + 23]([d, [v6, x[2]]])
        if v7:
            v8 = P[here + 1]([d, [x[2], x[1]]])
            v9 = P[here + 4]([d, [x[2], x[2], v8]])
            v10 = P[here + 6]([d, [x[0], v9]])
            return P[here + 4]([d, [x[0], x[2], v10]])
        else:
            return v6

T299(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 32]([d, [x, (x[0][0] * x[0][0]), x[0]]])
    return P[here + 27]([d, [x[0][0], P[here + 12]([d, [x[1][1], v3[1]]])]])

T300(P, here, a):
    d, x = a[0], a[1]
    v3 = [x[0][0][0], P[here + 11]([d, [x[0][1][1], x[2][1]]])]
    v4 = P[here + 21]([d, [v3, x[0][0]]])
    if v4:
        return P[here + 1]([d, [x[0][0][0], x[2]]])
    else:
        return x[2]

T301(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 33]([d, [x[0], 1]])
    v4 = P[here + 167]([d, [x[1], v3]])[0]
    v5 = P[here + 91]([d, v4])
    v6 = P[here + 99]([d, [v5, x[0]]])
    v7 = P[here + 113]([d, [[v5, v6], x[1][1]]])
    v8 = P[here + 13]([d, [len(v5), v7]])
    v9 = primitive(7, v8)
    v10 = P[here + 109]([d, [concat(v9, [len(v5)]), v6]])
    v11 = P[here + 116]([d, [v10, v4]])[2]
    return P[here + 140]([d, [x[1], v11]])

T302(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 63]([d, [x[2], x[1][1]]])
    return P[here + 35]([d, [[x[0], x[1]], v3, x[2]]])

T303(P, here, a):
    d, x = a[0], a[1]
    v3 = [x[1][0], concat(x[1][1], [x[2]])]
    v4 = primitive(9, [x[0][0], v3])
    v5 = P[here + 11]([d, [x[1][0], v4]])
    v6 = P[here + 18]([d, [v5, x[0][1]]])
    if v6:
        return x[1]
    else:
        return v5

T304(P, here, a):
    d, x = a[0], a[1]
    return P[here + 36]([d, [x[0], (x[0][0] * x[0][0]), x[1]]])

T305(P, here, a):
    d, x = a[0], a[1]
    return P[here + 38]([d, [x[0][0], x[0][1], x[2]]])

T306(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 40]([d, x[2]])
    v4 = [x[0], P[here + 52]([d, [[x[2], v3], x[1][1]]])]
    v5 = P[here + 15]([d, [x[1], v4]])
    if v5:
        return x[1]
    else:
        v6 = primitive(10, [x[1], v4])
        return P[here + 8]([d, [x[0], v6]])

T307(P, here, a):
    d, x = a[0], a[1]
    return P[here + 54]([d, [P[here + 54]([d, [x[0][0], x[1]]]), x[0][1]]])

T308(P, here, a):
    d, x = a[0], a[1]
    return P[here - 13]([d, [x[0][0], x[1], x[2]]])

T309(P, here, a):
    d, x = a[0], a[1]
    return P[here - 33]([d, [x[0][0], x[1], x[2]]])

T310(P, here, a):
    d, x = a[0], a[1]
    return P[here - 36]([d, [x[0][0], x[2], x[0][1][x[1]]]])

T311(P, here, a):
    d, x = a[0], a[1]
    return P[here - 37]([d, [x[0][0], x[1], x[2]]])

T312(P, here, a):
    d, x = a[0], a[1]
    return P[here - 39]([d, [x[0][0], x[2], x[0][1][x[1]]]])

T313(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 53]([d, [x[0][0], x[0][1][x[1]]]])])

T314(P, here, a):
    d, x = a[0], a[1]
    v3 = primitive(10, [x[0], x[0]])
    v4 = primitive(10, [x[1], x[1]])
    v5 = P[here + 11]([d, [x[0][0], v3]])
    v6 = P[here + 11]([d, [x[0][0], v4]])
    v7 = P[here + 5]([d, [[v5, v6, x[2]], ((x[0][0] * x[0][0]) + 1), [v5, v6]]])
    return primitive(10, [v7[1], v7[1]])

T315(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 17]([d, [x[0][1], x[2][0]]])
    if v3:
        return x[2]
    else:
        v4 = P[here + 1]([d, [x[0][1], x[0][2], x[2][0]]])
        v5 = P[here + 3]([d, [x[2][1], v4]])
        v6 = P[here + 22]([d, [x[0][0], v4, x[0][1]]])
        v7 = primitive(10, [x[2][0], P[here + 10]([d, [x[0][0][0], v6]])])
        v8 = P[here + 10]([d, [x[0][0][0], v7]])
        return [v8, v5]

T316(P, here, a):
    d, x = a[0], a[1]
    return P[here + 6]([d, [x, (len(x[1]) - 1), x[2]]])

T317(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 8]([d, [x[0][0][0], x[0][1][x[1]]]])
    v4 = primitive(10, [x[0][2], v3])
    v5 = P[here + 8]([d, [x[0][0][0], v4]])
    v6 = P[here + 15]([d, [x[0][0], v5]])
    if v6:
        return x[2]
    else:
        return v5

T318(P, here, a):
    d, x = a[0], a[1]
    v3 = [x[0][0], P[here + 11]([d, [x[0][1], x[1][1]]])]
    v4 = primitive(10, [v3, v3])
    return P[here + 7]([d, [x[0][0], v4]])

T319(P, here, a):
    d, x = a[0], a[1]
    return P[here - 6]([d, [x[0][0], x[1], x[2]]])

T320(P, here, a):
    d, x = a[0], a[1]
    return P[here - 7]([d, [x[0][0], x[1], x[2]]])

T321(P, here, a):
    d, x = a[0], a[1]
    v3 = primitive(10, [x[0], x[0]])
    v4 = primitive(10, [x[1], x[1]])
    v5 = primitive(10, [x[2], x[2]])
    v6 = P[here + 18]([d, [x[0][0], v4]])
    v7 = P[here + 18]([d, [x[0][0], v5]])
    v8 = P[here + 12]([d, [[v6, v7, x[3]], ((x[0][0] * x[0][0]) + 1), [0, v3]]])
    return v8[1]

T322(P, here, a):
    d, x = a[0], a[1]
    if x[2][0]:
        return x[2]
    else:
        v3 = P[here + 17]([d, [x[0][0][0], x[2][1]]])
        v4 = primitive(10, [v3, x[0][0]])
        v5 = P[here + 17]([d, [x[0][0][0], v4]])
        v6 = P[here + 2]([d, [x[0][1], v5, x[0][2]]])
        if v6[1]:
            return [
                0,
                P[here + 1](
                    [d, [x[0][1], P[here + 14]([d, [[v5, v6[2], x[0][2]], x[2][1]]])]]
                )
            ]
        else:
            return [1, x[2][1]]

T323(P, here, a):
    d, x = a[0], a[1]
    v3 = [x[0][0], P[here + 20]([d, [x[0][1], x[1]]])]
    return primitive(10, [v3, v3])

T324(P, here, a):
    d, x = a[0], a[1]
    v3 = primitive(5, x[0])
    return P[here + 22](
        [d, [[x[0], x[1], x[2], v3], (x[0][0] + 1), [(primitive(5, x[1]) div v3), 0, 0]]]
    )

T325(P, here, a):
    d, x = a[0], a[1]
    if x[2][1]:
        return x[2]
    else:
        if (x[1] < 2):
            return x[2]
        else:
            if (x[2][0] mod x[1]):
                return x[2]
            else:
                v3 = P[here + 1]([d, [x[0][0], x[0][1], x[1], x[0][2]]])
                v4 = primitive(9, [x[0][1], v3])
                if P[here + 24]([d, [v3, P[here + 14]([d, [x[0][0][0], v4]])]]):
                    return [(x[2][0] div (primitive(5, v3) div x[0][3])), 0, 0]
                else:
                    return [0, 1, v3]

T326(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [primitive(5, x[1]), x[2], primitive(5, x[0])]])
    return P[here + 28]([d, [[[x[1], v3], x[3]], ((x[0][0] * x[0][0]) + 1), x[0]]])

T327(P, here, a):
    d, x = a[0], a[1]
    if (((x[0] div x[2]) mod x[1]) = 0):
        return P[here]([d, [x[0], x[1], (x[1] * x[2])]])
    else:
        return x[2]

T328(P, here, a):
    d, x = a[0], a[1]
    return P[here + 29]([d, [x[0][0], x[0][1], x[2]]])

T329(P, here, a):
    d, x = a[0], a[1]
    if (
        mul(
            primitive(1, [x[0][0], x[2]]),
            mul(
                (primitive(1, [x[1], x[2]]) = 0),
                ((x[0][1] mod primitive(5, [x[1][0], concat(x[1][1], [x[2]])])) = 0)
            )
        )
    ):
        return [x[1][0], concat(x[1][1], [x[2]])]
    else:
        return x[1]

T330(P, here, a):
    d, x = a[0], a[1]
    return P[here + 30]([d, [[x[0][0], x[0][1], x[1]], x[0][2], x[1]]])

T331(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 32]([d, [x[2], x[0][2]]])
    v4 = P[here + 36]([d, v3])
    v5 = P[here + 48]([d, [[v3, v4], x[0][1][1]]])
    if (primitive(1, [x[0][0], x[2]]) * P[here + 18]([d, [x[0][1], [x[0][1][0], v5]]])):
        return v3
    else:
        return x[1]

T332(P, here, a):
    d, x = a[0], a[1]
    return P[here + 31]([d, [P[here + 31]([d, [x[0][0], x[1]]]), x[0][1]]])

T333(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 8]([d, [x[0][0], x[0][1][x[1]]]])])

T334(P, here, a):
    d, x = a[0], a[1]
    return P[here - 23]([d, [x[0][0], x[1], x[2]]])

T335(P, here, a):
    d, x = a[0], a[1]
    return P[here - 28]([d, [x[0][0], x[1], x[2]]])

T336(P, here, a):
    d, x = a[0], a[1]
    return P[here - 30]([d, [x[0][0], x[2], x[0][1][x[1]]]])

T337(P, here, a):
    d, x = a[0], a[1]
    return P[here - 31]([d, [x[0][0], x[2], x[0][1][x[1]]]])

T338(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 49]([d, [x[0][0], x[0][1][x[1]]]])])

T339(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][0]
    v4 = v3[2]
    v5 = v3[3]
    v6 = len(v4)
    v7 = len(v4[0])
    v8 = P[here + 1]([d, [x[2], v5[1], x[0][2], v7, v6, x[1]]])
    v9 = P[here + 300000]([d, [x[0], x[1], v8]])
    v10 = P[here + 550000]([d, [x[0], x[1], v9]])
    v11 = P[here + 10]([d, [v3[0], v4]])
    return P[here + 12]([d, [v11, v10]])

T340(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 13]([d, [x[3], x[0]]])
    v4 = P[here + 13]([d, [x[3], x[1]]])
    v5 = P[here + 96]([d, [v3, x[3], x[5], x[2]]])
    v6 = v3
    v7 = v3
    v8 = v3
    v9 = P[here + 1]([d, [v5, x[1], x[3], x[4]]])
    if len(v9):
        v10 = P[here + 38]([d, [x[3], v4]])
        v11 = v9[0]
        v12 = P[here + 8]([d, [1, (x[3] * (x[3] * (x[3] * (x[3] * x[3])))), 0]])
        v13 = P[here + 999]([d, [v12, v8, v10, v11, v9[1]]])
        if len(v13):
            v14 = P[here + 58]([d, [v13[0], x[5]]])
            v15 = P[here + 46]([d, x[5]])
            v16 = P[here + 93]([d, [[v15, x[5]], v13[1][1]]])
            return [v14, [x[3], v16]]
        else:
            return []
    else:
        return []

T341(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 19]([d, x[3]])
    v4 = P[here + 22]([d, [x, v3]])
    v5 = P[here + 25]([d, [x, v3]])
    if (v4 * v5):
        v6 = P[here + 28]([d, [x, v3]])
        v7 = P[here + 31]([d, [x, v3]])
        return [v6, v7]
    else:
        return []

T342(P, here, a):
    d, x = a[0], a[1]
    return (P[here + 4]([d, [[x[0][0], (x[1] * x[0][3]), 1, x[0][3]], 0]]) < x[0][3])

T343(P, here, a):
    d, x = a[0], a[1]
    return (P[here + 3]([d, [[x[0][0], x[1], x[0][3], x[0][3]], 0]]) < x[0][3])

T344(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, [[x[0][0], (x[1] * x[0][3]), 1, x[0][3]], 0]])
    v4 = x[0][0][((x[1] * x[0][3]) + v3)]
    v5 = P[here + 31]([d, [v4[1][1], x[0][1]]])
    v6 = P[here + 34]([d, [x[0][2], [x[0][2], v5]]])
    v7 = P[here + 42]([d, v4[0]])
    return [v3, v6, v7]

T345(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [[x[0][0], x[1], x[0][3], x[0][3]], 0]])
    v4 = P[here - 1]([d, [x[0], v3]])
    v5 = x[0][0][((v3 * x[0][3]) + x[1])]
    return [v4[0], v4[1], P[here + 53]([d, [v4[2], v5[0]]])]

T346(P, here, a):
    d, x = a[0], a[1]
    if (x[1] < x[0][3]):
        if len(x[0][0][(x[0][1] + (x[0][2] * x[1]))]):
            return x[1]
        else:
            return P[here]([d, [x[0], (x[1] + 1)]])
    else:
        return x[0][3]

T347(P, here, a):
    d, x = a[0], a[1]
    if (x[0] < x[1]):
        return P[here]([d, [(3 * x[0]), x[1], (x[2] + 1)]])
    else:
        return x[2]

T348(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 56]([d, x[0][2]])
    v4 = P[here + 64]([d, [v3, x[0][0]]])
    v5 = len(x[1])
    v6 = len(x[1][0])
    v7 = P[here + 81]([d, [[v4, x[1], v5], P[here + 11]([d, (v6 * v5)])]])
    return [v7, P[here + 37]([d, v7])]

T349(P, here, a):
    d, x = a[0], a[1]
    return x[0][0][x[0][1][(x[1] mod x[0][2])][(x[1] div x[0][2])]]

T350(P, here, a):
    d, x = a[0], a[1]
    if len(x[1]):
        return [
            P[here + 1]([d, [x[0], x[1][0]]]),
            [x[1][1][0], P[here + 82]([d, [x[0], x[1][1][1]]])]
        ]
    else:
        return []

T351(P, here, a):
    d, x = a[0], a[1]
    return P[here + 46]([d, [P[here + 46]([d, [x[0][0], x[1]]]), x[0][1]]])

T352(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        if P[here - 23]([d, [x[0][0], x[0][1][x[1]]]]):
            return 1
        else:
            return 0
    else:
        return 0

T353(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 27]([d, [x[0][0], x[0][1][x[1]]]])])

T354(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 29]([d, [x[0][0], x[0][1][x[1]]]])])
~~~
