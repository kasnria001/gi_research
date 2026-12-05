# 子程序体 T1168–T1586

给定当前表 P、地址 here 和输入 a，按以下指令执行。下标到子程序体的对应关系见[目录](../procedures.md)。

~~~text
T1168(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 185]([d, P[here + 165]([d, [x[0][0][0], x[3][0]]])[1]])
    v4 = P[here + 252]([d, [[x[2][2], x[0][0][0], x[1][2]], v3]])
    return [
        v4,
        P[here + 255](
            [
                d,
                [
                    [
                        x[0][0][2],
                        x[2][2],
                        x[0][0][0],
                        x[0][1],
                        x[0][3],
                        x[0][4],
                        x[2][4],
                        x[2][5],
                        x[3][1]
                    ],
                    x[2][6]
                ]
            ]
        ),
        []
    ]

T1169(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 229]([d, [x[0][0], x[0][1][x[1]]]])])

T1170(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 233]([d, [x[0][0], x[0][1][x[1]]]])])

T1171(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 234]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T1172(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 236]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T1173(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 238]([d, [x[0][0], x[0][1][x[1]]]])])

T1174(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 240]([d, [x[0][0], x[0][1][x[1]]]])])

T1175(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 242]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T1176(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 243]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T1177(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 245]([d, [x[0][0], x[0][1][x[1]]]])])

T1178(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 247]([d, [x[0][0], x[0][1][x[1]]]])])

T1179(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 249]([d, [x[0][0], x[0][1][x[1]]]])])

T1180(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 251]([d, [x[0][0], x[0][1][x[1]]]])])

T1181(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 253]([d, [x[0][0], x[0][1][x[1]]]])])

T1182(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 253]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T1183(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 255]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T1184(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 257]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T1185(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 256]([d, [x[0][0], x[0][1][x[1]]]])])

T1186(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 258]([d, [x[0][0], x[0][1][x[1]]]])])

T1187(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 260]([d, [x[0][0], x[0][1][x[1]]]])])

T1188(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 4999901]([d, x])
    v4 = P[here + 100]([d, [0, x[5], 0]])
    if (N0 < v3):
        if (v4 < v3):
            v5 = P[here - 4999857]([d, [x[1], x[2]]])
            if P[here - 4999658]([d, v5[1]]):
                return P[here + 1]([d, x])
            else:
                return P[here + 2]([d, x])
        else:
            return P[here - 5000000]([d, x])
    else:
        return P[here - 5000000]([d, x])

T1189(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 4999858]([d, [x[1], x[2]]])
    v4 = v3[0]
    v5 = v3[1]
    v6 = P[here - 4999681]([d, [x[6], v4]])
    v7 = P[here - 1](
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
        v10 = P[here - 4999663]([d, [x[4], v8]])
        v11 = P[here - 1]([d, [x[0], v9, v5, x[3], v10, x[5], [], 0, 2, x[9]]])
        if len(v11):
            return [P[here - 4999728]([d, [v8, v11[0]]]), v11[1]]
        else:
            return v11
    else:
        return v7

T1190(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 4999993]([d, x])
    v4 = P[here + 108]([d, [[v3[1][0], v3[2]], x[5]]])
    v5 = [
        v3[3][0],
        v3[3][1],
        v3[3][2],
        v3[3][3],
        v3[3][4],
        v4,
        v3[3][6],
        v3[3][7],
        v3[3][8],
        v3[3][9]
    ]
    v6 = P[here + 1]([d, v5])
    return P[here - 4999713]([d, [[x[0], v3[2], v3[1], v3[0]], v6]])

T1191(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 4000002]([d, x])
    v4 = primitive(5, v3[0])
    v5 = P[here + 1]([d, [v3[0][0], v3[0], v4]])
    return P[here + 2]([d, [x, v3, v5, v4]])

T1192(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 116]([d, [x[2], x[0], d]])
    if v3:
        return [0]
    else:
        return primitive(21, x[1])

T1193(P, here, a):
    d, x = a[0], a[1]
    if x[2][0]:
        if (1 < x[2][3]):
            return P[here + 2]([d, [x[0], x[1], x[2]]])
        else:
            return P[here + 3]([d, [x[0], x[1], x[2]]])
    else:
        return P[here + 1]([d, [x[0], x[1][1], x[1][2], x[3]]])

T1194(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 3999887]([d, [0, x[0][1][1], x[1], x[3], x[0][0]]])
    v4 = P[here - 3999852]([d, [x[0][1], x[1]]])
    return P[here + 3]([d, [[x[0], v4, x[2]], v3]])

T1195(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 3999997]([d, [x[2][4], x[1][3], x[2][1], x[2][3], x[0][0]]])
    v4 = P[here - 3999590]([d, [[x[0][0], v3[2]], x[0][1][1]]])
    v5 = P[here - 3999578]([d, [0, v3[2]]])
    v6 = P[here - 3999986]([d, [[x[0][0], v3[3]], [(x[0][0] * x[0][0]), v4], v3[0], v5]])
    v5 = (primitive(5, x[0][1]) div primitive(5, v6))
    v6 = P[here - 3999888]([d, [0, v4, v3[0], v5, (x[0][0] * x[0][0])]])
    v7 = P[here - 3999581]([d, [[x[0][0], v3[3]], v6]])
    v8 = P[here - 3999578]([d, [0, v3[2]]])
    v9 = P[here - 3999986]([d, [[x[0][0], v3[3]], [(x[0][0] * x[0][0]), v4], v3[0], v8]])
    v10 = P[here - 3999985](
        [d, [x[1][2], x[1][4], x[2][1], x[2][2], x[2][3], v3[1], x[0][0], v3[3]]]
    )
    return P[here + 2]([d, [[x[0], v9, v10], v7]])

T1196(P, here, a):
    d, x = a[0], a[1]
    if ((((((1 * x[2][1]) * x[2][1]) * x[2][1]) * x[2][1]) * x[2][1]) < ((1 * x[0][9]) * x[0][9])):
        return P[here + 2]([d, x])
    else:
        return P[here - 5000008]([d, x[0]])

T1197(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 131]([d, x])
    return P[here - 3999809]([d, P[here - 3999803]([d, [0, v3, []]])])

T1198(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 3999983]([d, x])
    return P[here + 1]([d, v3])

T1199(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 138]([d, x])
    return P[here - 3999812]([d, P[here - 3999806]([d, [0, v3, []]])])

T1200(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 3999910]([d, [x[0][0][4], x[1][1]]])
    return [
        x[1][1],
        P[here - 13](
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

T1201(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 3999911]([d, [x[0][0][4], x[1]]])
    return [
        x[1],
        if_value(
            x[0][4],
            P[here + 6](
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
            P[here - 14](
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

T1202(P, here, a):
    d, x = a[0], a[1]
    v3 = x[2][1]
    if (1 < v3):
        return (x[1] + ((2 * P[here + 145]([d, v3])[0]) - 1))
    else:
        return x[1]

T1203(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 4999886]([d, [x[1][0], x[0][0]]])
    if (x[1][1] < x[0][1]):
        v4 = x[1][1]
    else:
        v4 = x[0][1]
    return [
        P[here - 4999895]([d, [v3, v3]]),
        v4,
        (if (x[1][2] < v4) then x[1][2] else v4),
        (if (x[1][3] < x[0][1]) then x[1][3] else x[0][1])
    ]

T1204(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 2000019]([d, x])
    v4 = P[here + 1]([d, v3[0]])
    v5 = P[here + 2]([d, v4])
    v6 = P[here + 3]([d, v5])
    v7 = P[here + 150]([d, [v3[1], v6[1]]])
    return P[here - 2000015]([d, [v6[0], v7]])

T1205(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 3]([d, x])
    v4 = P[here - 1998019]([d, [x[0][0], v3, 0]])
    v5 = P[here - 1998019]([d, [x[0][0], v3, 1]])
    return [x[0][0][0], x[0][0][1], x[0][0][2], v4, v5, v3[1]]

T1206(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 1699012]([d, [x[1][1], 64]])
    v4 = len(P[here - 1698382]([d, x[0][2]]))
    return P[here + 3](
        [d, [[[x[0], x[1], x[2], x[3], x[4], x[5], v3, v4, len(v3)], 0, [], [], [], 0], []]]
    )

T1207(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 1399023]([d, x])
    return P[here + 3]([d, v3])

T1208(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 1998023]([d, x])
    if v3[0]:
        if v3[1]:
            v4 = P[here - 24]([d, v3[2]])
        else:
            v4 = P[here - 5000024]([d, v3[2]])
        return P[here]([d, [v3[3], v4]])
    else:
        return v3[1]

T1209(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 1699024]([d, x])
    if v3[0]:
        if v3[1]:
            v4 = P[here - 25]([d, v3[2]])
        else:
            v4 = P[here - 5000025]([d, v3[2]])
        return P[here]([d, [v3[3], v4]])
    else:
        return v3[1]

T1210(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 1399024]([d, [x[0][1][1], 65]])
    v4 = P[here - 1398997]([d, [x[2], x]])
    return P[here + 1]([d, [[0, x, v3, 0, [[], []], v4], 0]])

T1211(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 1398995]([d, x])
    if v3[0]:
        if v3[1]:
            v4 = P[here - 27]([d, v3[2]])
        else:
            v4 = P[here - 5000027]([d, v3[2]])
        return P[here]([d, [v3[3], v4]])
    else:
        return v3[1]

T1212(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 1999980]([d, [x[0][1], x[0][2], x[1][1]]])
    v4 = P[here - 1999930]([d, [x[0][0][0], v3]])
    v5 = P[here - 2000023]([d, [x[0][3], x[1][0]]])
    v6 = P[here - 1999910]([d, [x[0][0][4], v5]])
    v7 = P[here - 2000022]([d, [x[0][0][5], x[0][4], x[0][5]]])
    return [
        v5,
        P[here - 30](
            [
                d,
                [
                    x[0][0][0],
                    v4,
                    x[0][0][2],
                    x[0][0][3],
                    v6,
                    v7,
                    x[0][0][6],
                    x[0][0][7],
                    x[0][0][8],
                    x[0][0][9]
                ]
            ]
        )
    ]

T1213(P, here, a):
    d, x = a[0], a[1]
    if (N0 < x[0]):
        if (d < x[0]):
            return P[here + 1]([d, x])
        else:
            return P[here - 5000040]([d, x])
    else:
        return P[here - 5000040]([d, x])

T1214(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 5000032]([d, x])
    if len(v3[3][5]):
        v4 = [
            [
                v3[3][5][0][0],
                v3[3][5][0][1],
                (if (v3[3][5][0][2] < d) then v3[3][5][0][2] else d),
                0
            ]
        ]
    else:
        v4 = v3[3][5]
    v5 = [
        v3[3][0],
        v3[3][1],
        v3[3][2],
        v3[3][3],
        v3[3][4],
        v4,
        v3[3][6],
        v3[3][7],
        v3[3][8],
        v3[3][9]
    ]
    v6 = P[here - 41]([d, v5])
    return P[here - 4999752]([d, [[x[0], v3[2], v3[1], v3[0]], v6]])

T1215(P, here, a):
    d, x = a[0], a[1]
    return P[here - 87]([d, [x[0][0], x[2], x[0][1][x[1]]]])

T1216(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[2]])
    v4 = P[here + 4]([d, [x[0], x[1], (E_degree * (v3[0] + 1))]])
    return (x[0] < (v4 + 1))

T1217(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 138]([d, [x[0][0], x[0][1][x[1]]]])])

T1218(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 142]([d, [x[0][0], x[0][1][x[1]]]])])

T1219(P, here, a):
    v1 = P[here + 3](a)
    if v1[0]:
        return P[here + 1](v1)
    else:
        return [1, 0]

T1220(P, here, a):
    v1 = P[here + 14](a[0])
    v2 = P[here + 17]([[a[1], a[2], v1], a[0], 0])
    v3 = P[here + 1]([a, v1, v2])
    v4 = P[here + 161]([v3[0], (a[0] * a[0]), []])
    v5 = P[here + 37]([v3[1], a[0], [P[here + 25]([a[0], v1]), 1]])
    if v5[1]:
        return P[here + 29]([v5[0], v4])
    else:
        return [0]

T1221(P, here, a):
    v1 = (a[2] + 6)
    v2 = (a[0][0] * v1)
    v3 = (v2 * v2)
    v4 = P[here + 13](v2)
    v5 = P[here + 13](v3)
    return [
        [a[0][1], a[0][1], a[0][0], a[1], v1, v2, v3, v4, v5],
        [a[0][1], a[0][2], a[0][0], a[1], v1, v2, v3, v4, v5]
    ]

T1222(P, here, a):
    v1 = a[0]
    v2 = P[here + 1](v1)
    return [v1, P[here + 4]([[a, v1, v2, 1], v2]), P[here + 4]([[a, v1, v2, (1 + (v1 * v1))], v2])]

T1223(P, here, a):
    return P[here + 1]([a, a, 0, []])

T1224(P, here, a):
    if (a[2] < a[1]):
        return P[here]([a[0], a[1], (a[2] + 1), P[here + 1]([a[0], a[2], a[3]])])
    else:
        return a[3]

T1225(P, here, a):
    return concat(a[2], [a[1]])

T1226(P, here, a):
    return P[here + 1]([a, len(a[1]), 0, []])

T1227(P, here, a):
    return concat(a[2], [P[here + 1]([a[0][0], a[0][1][a[1]]])])

T1228(P, here, a):
    return P[here + 1]([[a[0][0], (a[0][3] + (a[0][1] * a[1]))], a[0][2]])

T1229(P, here, a):
    return a[0][0][(a[0][1] + a[1])]

T1230(P, here, a):
    return P[here + 1]([a, a[1], 0, a[2]])

T1231(P, here, a):
    return P[here + 1]([a[0][0], a[1], a[2]])

T1232(P, here, a):
    v1 = len(P[here + 1]([a[0][0][a[1]], a[0][2]]))
    if (a[2] < v1):
        v2 = v1
    else:
        v2 = a[2]
    v3 = len(P[here + 1]([a[0][1][a[1]], a[0][2]]))
    if (v2 < v3):
        return v3
    else:
        return v2

T1233(P, here, a):
    v1 = a[0][1][a[1]]
    if P[here + 1]([a[0][0], v1]):
        return concat(a[2], [v1])
    else:
        return a[2]

T1234(P, here, a):
    return (a[0][a[1]] = 1)

T1235(P, here, a):
    return a[0]

T1236(P, here, a):
    return P[here + 4]([[], a[1], concat(P[here + 1]([[1], a[0]]), [len(a[1])])])

T1237(P, here, a):
    return P[here + 1]([a, len(a[1]), 0, a[0]])

T1238(P, here, a):
    return concat(a[2], [a[0][1][a[1]]])

T1239(P, here, a):
    return P[here + 1]([a, len(a[1]), 0, a[2]])

T1240(P, here, a):
    return P[here + 1]([a[0][0], a[2], a[0][1][a[1]]])

T1241(P, here, a):
    return P[here - 6]([a[1], a[2]])

T1242(P, here, a):
    if a[2][1]:
        if (a[2][0][a[1]] < a[0][2]):
            return a[2]
        else:
            return P[here + 1]([a[0], a[2][0], a[1]])
    else:
        return a[2]

T1243(P, here, a):
    v1 = P[here + 2]([a, a[0][3]])
    if (v1 < a[0][2]):
        return P[here + 1]([a[0], a[2], v1, a[1]])
    else:
        return [a[1], 0]

T1244(P, here, a):
    v1 = P[here + 13]([a[0], a[1], a[2]])
    v2 = P[here + 14]([a[0][0], a[0][2], a[0][3], a[1]])
    return [P[here + 9]([[v1[0], v2, a[3], a[0][2]], a[0][3]]), 1]

T1245(P, here, a):
    return P[here + 1]([a, len(a[1]), 0, 0])

T1246(P, here, a):
    if (a[2] < a[1]):
        return a[2]
    else:
        if P[here + 1]([a[0][0], a[0][1][a[1]]]):
            return a[1]
        else:
            return (a[1] + 1)

T1247(P, here, a):
    v1 = P[here + 1]([[a[0][1], a[1]], a[0][0][3]])
    if v1:
        return 0
    else:
        if len(P[here + 9]([a[0][0], a[0][2], a[1]])):
            return 1
        else:
            return 0

T1248(P, here, a):
    if a[2]:
        return 1
    else:
        if P[here + 1]([a[0][0], a[0][1][a[1]]]):
            return 1
        else:
            return 0

T1249(P, here, a):
    return (a[0][0][a[1]] = a[0][1])

T1250(P, here, a):
    if (a[0][1][a[1]] < a[0][3]):
        return a[0][0][a[1]]
    else:
        return a[0][2][a[1]]

T1251(P, here, a):
    v1 = P[here + 1]([a[0][0], a[0][2], a[0][3], a[1]])
    v2 = P[here + 1]([a[0][1], a[0][2], a[0][3], a[2]])
    v3 = P[here + 18]([v1, v2, a[0][3], a[0][2]])
    if v3[1]:
        return []
    else:
        return P[here + 39](
            [
                [
                    [a[0][2], a[0][4], a[0][5], a[0][6], v1, a[0][3], a[0][7], a[0][8]],
                    a[0][0],
                    a[0][1]
                ],
                (a[0][2] - 1),
                [v3[0], [a[0][2], [a[0][3]]]]
            ]
        )

T1252(P, here, a):
    return P[here + 1]([[a[0], a[1], a[2]], a[1], P[here + 5]([[a[1], a[3]], a[2]])])

T1253(P, here, a):
    return P[here + 5]([[a[0][0], a[0][1], a[0][2], a[1], a[2]], a[0][2]])

T1254(P, here, a):
    if (a[1] = a[0][1]):
        return 0
    else:
        return a[0][0]

T1255(P, here, a):
    if (a[0][4][a[1]] < a[0][1]):
        return a[0][4][a[1]]
    else:
        if P[here + 1]([[a[0], a[1]], a[0][2]]):
            return (a[0][3] + 1)
        else:
            return a[0][1]

T1256(P, here, a):
    return ((a[0][0][4][a[1]] = a[0][0][3]) * a[0][0][0][a[1]][a[0][1]])

T1257(P, here, a):
    v1 = P[here + 1]([[a[0], a[2]], a[2]])
    v2 = P[here + 1]([[a[1], a[2]], a[2]])
    v3 = P[here + 9]([[a[0], v1, a[1], v2, a[2]], a[2]])
    return [v3, P[here + 17]([[v3, a[3]], a[2]])]

T1258(P, here, a):
    return len(P[here + 1]([[a[0], a[1]], a[0][1]]))

T1259(P, here, a):
    if (a[0][0][0][a[1]] = a[0][0][0][a[0][1]]):
        return (a[1] < a[0][1])
    else:
        return 0

T1260(P, here, a):
    return P[here + 1]([[a[0], a[1]], a[0][4]])

T1261(P, here, a):
    if (a[0][0][2][a[1]] = a[0][0][0][a[0][1]]):
        return (a[0][0][3][a[1]] = a[0][0][1][a[0][1]])
    else:
        return 0

T1262(P, here, a):
    if len(a[2]):
        v1 = P[here + 1](a)
        v2 = P[here - 231](v1[3])
        return P[here + 38]([[v1[0], v1[1], v1[2]], a[2][0], v2])
    else:
        return []

T1263(P, here, a):
    v1 = concat(a[0][0], [a[1]])
    v2 = P[here + 1]([[v1, a[0][1], v1[5]], v1[5]])
    v3 = P[here + 1]([[v1, a[0][2], a[2][0]], v1[5]])
    v4 = P[here + 9]([[v1, a[0][1], v1[5], v2], v1[7]])
    v5 = P[here + 9]([[v1, a[0][2], a[2][0], v3], v1[7]])
    v6 = P[here + 13]([v1, a[2][1][1]])
    v7 = P[here + 33]([[], v1[7]])
    return [v1, v2, v3, [v1[1], [v1[3], [v1[3], v6], v7, v4, v5, [], [], 0, 2, v1[3]]]]

T1264(P, here, a):
    return P[here + 1]([[a[0], a[1]], a[0][0][5]])

T1265(P, here, a):
    return mul(
        (a[0][0][0][4][a[1]] = (a[0][0][0][4][a[0][1]] + 1)),
        a[0][0][1][a[0][0][2][a[0][1]]][a[0][0][2][a[1]]]
    )

T1266(P, here, a):
    if (
        mul(
            (a[0][0][4][((a[1] div a[0][0][2]) div a[0][0][1])] = a[0][0][8]),
            (a[0][0][4][((a[1] mod a[0][0][2]) div a[0][0][1])] = a[0][0][8])
        )
    ):
        if (
            mul(
                lt(
                    ((a[1] div a[0][0][2]) mod a[0][0][1]),
                    len(a[0][3][((a[1] div a[0][0][2]) div a[0][0][1])])
                ),
                lt(
                    ((a[1] mod a[0][0][2]) mod a[0][0][1]),
                    len(a[0][3][((a[1] mod a[0][0][2]) div a[0][0][1])])
                )
            )
        ):
            return add(
                add(
                    2,
                    eq(
                        at(
                            a[0][3][((a[1] div a[0][0][2]) div a[0][0][1])],
                            ((a[1] div a[0][0][2]) mod a[0][0][1])
                        ),
                        at(
                            a[0][3][((a[1] mod a[0][0][2]) div a[0][0][1])],
                            ((a[1] mod a[0][0][2]) mod a[0][0][1])
                        )
                    )
                ),
                mul(
                    2,
                    at(
                        at(
                            a[0][1],
                            at(
                                a[0][2],
                                at(
                                    a[0][3][((a[1] div a[0][0][2]) div a[0][0][1])],
                                    ((a[1] div a[0][0][2]) mod a[0][0][1])
                                )
                            )
                        ),
                        at(
                            a[0][2],
                            at(
                                a[0][3][((a[1] mod a[0][0][2]) div a[0][0][1])],
                                ((a[1] mod a[0][0][2]) mod a[0][0][1])
                            )
                        )
                    )
                )
            )
        else:
            return 1
    else:
        return 0

T1267(P, here, a):
    return P[here + 17]([P[here + 1]([a[0], a[1]]), P[here + 9]([a[0], a[0][6]])])

T1268(P, here, a):
    return P[here + 1]([[a[0], a[1]], a[0][7]])

T1269(P, here, a):
    return add(
        add(
            ((a[1] mod a[0][0][2]) mod a[0][0][1]),
            (a[0][0][1] * a[0][1][((a[1] mod a[0][0][2]) div a[0][0][1])])
        ),
        mul(
            a[0][0][2],
            add(
                ((a[1] div a[0][0][2]) mod a[0][0][1]),
                (a[0][0][1] * a[0][1][((a[1] div a[0][0][2]) div a[0][0][1])])
            )
        )
    )

T1270(P, here, a):
    return add(
        if_value(
            ((a[1] mod a[0][0][2]) = (a[0][0][1] * (a[0][1] div a[0][0][1]))),
            a[0][1],
            if_value(
                ((a[1] mod a[0][0][2]) = a[0][1]),
                (a[0][0][1] * (a[0][1] div a[0][0][1])),
                (a[1] mod a[0][0][2])
            )
        ),
        mul(
            a[0][0][2],
            if_value(
                ((a[1] div a[0][0][2]) = (a[0][0][1] * (a[0][1] div a[0][0][1]))),
                a[0][1],
                if_value(
                    ((a[1] div a[0][0][2]) = a[0][1]),
                    (a[0][0][1] * (a[0][1] div a[0][0][1])),
                    (a[1] div a[0][0][2])
                )
            )
        )
    )

T1271(P, here, a):
    return 1

T1272(P, here, a):
    if len(a[2]):
        v1 = P[here + 1]([[a[0][0], a[0][1]], a[0][0][5]])
        return [
            P[here + 17]([a[1], P[here + 9]([[a[0][0], a[0][2], v1], a[2][0]])]),
            P[here + 21]([a[0][0][0], P[here + 14]([[a[0][0], a[0][1], v1], a[2][1][1]])])
        ]
    else:
        return []

T1273(P, here, a):
    return P[here + 1]([[a[0], a[1]], a[0][0][6]])

T1274(P, here, a):
    if (a[0][0][0][4][(a[1] div a[0][0][0][1])] = a[0][0][0][8]):
        if ((a[1] mod a[0][0][0][1]) < len(a[0][0][1][(a[1] div a[0][0][0][1])])):
            return (a[0][0][1][(a[1] div a[0][0][0][1])][(a[1] mod a[0][0][0][1])] = a[0][1])
        else:
            return 0
    else:
        return 0

T1275(P, here, a):
    if (a[0][0][0][4][a[1]] < (a[0][0][0][8] + 1)):
        return div(
            mod(
                a[0][1][((a[0][0][0][1] * a[1]) + (a[0][0][0][2] * (a[0][0][0][1] * a[1])))],
                a[0][0][0][2]
            ),
            a[0][0][0][1]
        )
    else:
        if (a[0][0][0][4][a[1]] = (a[0][0][0][8] + 1)):
            if (
                lt(
                    mod(
                        mod(
                            a[0][1][(a[0][0][2][a[1]] + (a[0][0][0][2] * a[0][0][2][a[1]]))],
                            a[0][0][0][2]
                        ),
                        a[0][0][0][1]
                    ),
                    len(
                        at(
                            a[0][0][1],
                            div(
                                mod(
                                    a[0][1][(a[0][0][2][a[1]] + (a[0][0][0][2] * a[0][0][2][a[1]]))],
                                    a[0][0][0][2]
                                ),
                                a[0][0][0][1]
                            )
                        )
                    )
                )
            ):
                return at(
                    at(
                        a[0][0][1],
                        div(
                            mod(
                                at(
                                    a[0][1],
                                    (a[0][0][2][a[1]] + (a[0][0][0][2] * a[0][0][2][a[1]]))
                                ),
                                a[0][0][0][2]
                            ),
                            a[0][0][0][1]
                        )
                    ),
                    mod(
                        mod(
                            a[0][1][(a[0][0][2][a[1]] + (a[0][0][0][2] * a[0][0][2][a[1]]))],
                            a[0][0][0][2]
                        ),
                        a[0][0][0][1]
                    )
                )
            else:
                return a[1]
        else:
            return a[1]

T1276(P, here, a):
    return concat(a[2], [P[here - 7]([a[0][0], a[0][1][a[1]]])])

T1277(P, here, a):
    return a[0][a[1]]

T1278(P, here, a):
    return P[here + 1]([[], a[1], [a[0], [a[1][0]]]])

T1279(P, here, a):
    if primitive(1, [a[1], a[2]]):
        return a[1]
    else:
        return [a[1][0], concat(a[1][1], [a[2]])]

T1280(P, here, a):
    v1 = P[here + 20]([a[0], (a[1] div a[0][2]), (a[1] mod a[0][2])])
    if len(v1):
        v2 = P[here + 21]([a[0][0], a[0][2], a[0][3], (a[1] div a[0][2])])
        v3 = P[here + 21]([a[0][0], a[0][2], a[0][3], (a[1] mod a[0][2])])
        v4 = P[here + 5](v1[0])
        v5 = P[here + 1]([[v1[0], v2, v3, v4, a[0][2]], a[0][3]])
        return P[here + 17]([a[2], concat(v1[1][1], [v5])])
    else:
        return a[2]

T1281(P, here, a):
    if (a[0][1][a[1]] < a[0][4]):
        return a[0][0][a[1]]
    else:
        if (a[0][2][a[1]] < a[0][4]):
            return a[0][3][a[1]]
        else:
            return a[1]

T1282(P, here, a):
    return P[here + 1]([a, P[here + 5](len(a))])

T1283(P, here, a):
    return P[here + 4]([a[1], a[0]])

T1284(P, here, a):
    return (a[1] = a[0])

T1285(P, here, a):
    if len(a[2]):
        v1 = P[here + 1](a)
        v2 = P[here - 360](v1[3])
        return P[here + 38]([[v1[0], v1[1], v1[2]], a[2][0], v2])
    else:
        return []

T1286(P, here, a):
    return P[here + 1]([a, len(a[0]), 0, []])

T1287(P, here, a):
    return concat(a[2], [(if (a[1] = a[0][1]) then a[0][2] else a[0][0][a[1]])])

T1288(P, here, a):
    return P[here + 1]([a, a[0], 0, []])

T1289(P, here, a):
    return concat(a[2], [a[0][1]])

T1290(P, here, a):
    if a[2][2]:
        return a[2]
    else:
        v1 = a[0][1][a[1]]
        v2 = a[2][0][v1]
        if (v2 = v1):
            return a[2]
        else:
            v3 = a[0][2][((a[1] * a[0][0]) + v2)]
            if len(v3):
                return [P[here - 28]([P[here - 24](v3[0]), a[2][0]]), concat(a[2][1], [v3[1]]), 0]
            else:
                return [a[2][0], a[2][1], (a[1] + 1)]

T1291(P, here, a):
    return concat(a[1], [[1, a[2]], [2, (a[0] + len(a[1])), ((a[0] + len(a[1])) - 1)]])

T1292(P, here, a):
    v1 = P[here - 8]([[a[0][0], a[0][1], a[1][0]], len(a[0][1]), [a[2], [], 0]])
    if v1[2]:
        v2 = a[0][1][(v1[2] - 1)]
        v3 = P[here - 4]([len(a[1][1]), v1[1], [a[3]]])
        return [
            P[here - 17](
                [
                    a[1][0],
                    (((v1[2] - 1) * a[0][0]) + v1[0][v2]),
                    [v1[0], ((len(a[1][1]) + len(v3)) - 1)]
                ]
            ),
            P[here - 14]([a[1][1], v3])
        ]
    else:
        return a[1]

T1293(P, here, a):
    return P[here - 4]([a[0], a[2], a[0][2][(a[1] + 1)], [0, a[1]]])

T1294(P, here, a):
    v1 = a[2][0][(a[1] div a[0][3])]
    v2 = a[2][0][(a[1] mod a[0][3])]
    if len(v1):
        if len(v2):
            return P[here - 8]([a[0], a[2], P[here - 41]([v1[0], v2[0]]), [2, v1[1], v2[1]]])
        else:
            return a[2]
    else:
        return a[2]

T1295(P, here, a):
    return P[here - 7]([a[0], (a[0][3] * a[0][3]), a[2]])

T1296(P, here, a):
    v1 = [P[here - 24]([a[3], []]), []]
    v2 = P[here - 12]([a, (len(a[2]) - 1), v1])
    return P[here - 4]([a, (a[3] + 1), v2])

T1297(P, here, a):
    return P[here - 4]([a[0][0], a[1], a[0][1], (len(a[1]) * a[0][0])])

T1298(P, here, a):
    v1 = a[0][0]
    v2 = P[here - 4](v1)
    v3 = P[here - 1]([a[0], v2])
    return [v3, P[here - 26]([[v1, v2, v3[0]], v1, [a[1], [], 0]])]

T1299(P, here, a):
    return (P[here - 1](a)[1][2] = 0)

T1300(P, here, a):
    return (a[2] * (1 + P[here + 1]([[a[0][0], a[0][1], a[1]], a[0][0], 0])))

T1301(P, here, a):
    return (a[2] + (0 < len(a[0][1][((a[0][2] * a[0][0]) + a[1])])))

T1302(P, here, a):
    v1 = a[0]
    v2 = P[here - 13](v1)
    v3 = P[here - 10]([a, v2])
    return P[here - 8]([[v1, v3[0]], v1, 1])

T1303(P, here, a):
    v1 = a[0][0][(a[0][1] + a[1])]
    if len(v1):
        return concat(a[2], [v1[0]])
    else:
        return a[2]

T1304(P, here, a):
    v1 = a[0][0]
    v2 = P[here - 37]([a[1], P[here - 9](v1)])
    v3 = P[here - 6]([a[0], v2])
    return P[here - 4]([[v3[0], (len(a[1]) * v1)], (v1 * v1), []])

T1305(P, here, a):
    if (len(a[0][1]) - 1):
        v1 = P[here - 1](a)
        v2 = v1[0][1]
        v3 = P[here - 23]([len(v2), v1[1][1], [[0, 0], [1, len(v2)], [2, (len(v2) + 1), len(v2)]]])
        return [1, concat(P[here - 33]([v2, v3]), [[1, ((len(v2) + len(v3)) - 1)]])]
    else:
        return [1, []]

T1306(P, here, a):
    v1 = P[here + 1](a[0])
    return P[here + 4]([[[v1, a[1]], a[0]], a[0], v1])

T1307(P, here, a):
    return P[here + 1]([a[0], a[0][0][0], a[2]])

T1308(P, here, a):
    v1 = P[here + 1]([[a[1][0], a[1][a[2]]], a[1]])
    v2 = P[here + 5]([a[0][0], a[0][1], v1])
    if P[here + 17]([v2[0], v2, 0]):
        return v2
    else:
        return a[1]

T1309(P, here, a):
    if (a[1] = a[0][1]):
        return a[0][0]
    else:
        return a[1]

T1310(P, here, a):
    return P[here + 1]([a[0][0], a[0][1], a[2]])

T1311(P, here, a):
    return P[here + 1]([a[2], a[0], a[1]])

T1312(P, here, a):
    v1 = a[0][a[2]]
    v2 = a[0][a[1][a[2]]]
    return P[here - 15]([[a[1][v1], a[1][v2]], a[1]])

T1313(P, here, a):
    if (a[2] = a[0]):
        return a[1]
    else:
        return 1

T1314(P, here, a):
    v1 = a[0]
    v2 = v1[0]
    v3 = (v2 * v2)
    v4 = P[here + 1](v3)
    v5 = P[here + 4]([[v2, v4], v1[1]])
    v6 = P[here + 12]([v3, v5])
    v7 = P[here + 1](v2)
    v8 = P[here + 44]([v6, v7])
    v9 = P[here + 48]([v8, v8])
    v10 = v8[P[here + 62]([P[here + 57](v9), v9])]
    v11 = v8[P[here + 62]([(a[2] * (a[1] - a[2])), v9])]
    v12 = P[here + 66]([[v6, v2, v10, v7], v7])
    v13 = P[here + 74]([[v12, v6, v2, v11, v7], v4, []])
    return P[here + 98]([[v13, P[here + 1](len(v13))], v7])

T1315(P, here, a):
    return P[here + 1]([[a[1], a[0][0]], a[0][1]])

T1316(P, here, a):
    return ((a[0][1] * a[0][0][(a[1] div a[0][1])]) + a[0][0][(a[1] mod a[0][1])])

T1317(P, here, a):
    v1 = P[here + 1](a[0])
    v2 = P[here + 4]([0, a[1]])
    return P[here + 20]([[v1, v2], ((a[0] * a[0]) + 1), v1])

T1318(P, here, a):
    return P[here + 1](a[1])

T1319(P, here, a):
    return P[here + 1]([[a[1], a[2]], a[0]])

T1320(P, here, a):
    v1 = a[0][0][a[1]]
    v2 = a[0][0][a[0][1][a[1]]]
    if (v2 < v1):
        return v2
    else:
        return v1

T1321(P, here, a):
    return P[here + 1]([a[1], a[0]])

T1322(P, here, a):
    return len(P[here + 1](a))

T1323(P, here, a):
    return P[here + 1]([[], a, 0])

T1324(P, here, a):
    if (a[1] < a[2]):
        return a[2]
    else:
        return a[1]

T1325(P, here, a):
    return P[here + 1]([[a[0][0], a[0][1], a[0][2], a[1]], a[0][3]])

T1326(P, here, a):
    return (a[0][0][((a[0][1] * a[0][3]) + a[1])] = a[0][2])

T1327(P, here, a):
    if (a[0][1][a[2]] = a[0][3]):
        v1 = P[here + 1]([a[0][0], a[0][4], (a[2] div a[0][2]), (a[2] mod a[0][2])])
        if P[here + 14]([v1, a[1]]):
            return a[1]
        else:
            return concat(a[1], [v1])
    else:
        return a[1]

T1328(P, here, a):
    v1 = P[here + 1]([[a[0], a[2], a[3]], a[1]])
    return P[here + 5]([[a[0], v1], a[1]])

T1329(P, here, a):
    if a[0][0][a[0][1]][a[1]]:
        return 0
    else:
        return a[0][0][a[0][2]][a[1]]

T1330(P, here, a):
    return P[here + 1]([[a[0][0], a[1]], a[0][1]])

T1331(P, here, a):
    return P[here + 1]([a, len(a[1]), 0, 1])

T1332(P, here, a):
    if a[2]:
        if P[here + 1]([a[0][0], a[0][1][a[1]]]):
            return 1
        else:
            return 0
    else:
        return 0

T1333(P, here, a):
    return (1 - a[0][0][a[1]][a[0][1]])

T1334(P, here, a):
    return P[here + 1]([a, len(a[0]), 0, (len(a[0]) = len(a[1]))])

T1335(P, here, a):
    if a[2]:
        return (a[0][0][a[1]] = a[0][1][a[1]])
    else:
        return 0

T1336(P, here, a):
    return (a[0][0][a[1]][a[0][1]] = 1)

T1337(P, here, a):
    v1 = a[0]
    v2 = v1[0]
    v3 = (v2 * v2)
    v4 = P[here + 1](v3)
    v5 = P[here + 4]([[v2, v4], v1[1]])
    v6 = P[here + 12]([v3, v5])
    v7 = P[here + 1](v2)
    v8 = P[here + 44]([v6, v7])
    v9 = P[here + 48]([v8, v8])
    v10 = v8[P[here + 62]([(a[2] * (a[1] - a[2])), v9])]
    v11 = P[here + 66]([[v6, v2, v10, v7], v7])
    v12 = P[here + 70]([[v6, v2, v6[0], 0], v7])
    v13 = P[here + 106]([[v11, v7], (a[2] - 1), v12])
    v10 = v8[P[here + 62]([0, v13])]
    v11 = v8[P[here + 62]([(a[2] * (a[1] - a[2])), v9])]
    v12 = P[here + 66]([[v6, v2, v10, v7], v7])
    v13 = P[here + 74]([[v12, v6, v2, v11, v7], v4, []])
    return P[here + 98]([[v13, P[here + 1](len(v13))], v7])

T1338(P, here, a):
    return P[here + 1]([[a[0][0], a[2], a[0][1]], a[0][1]])

T1339(P, here, a):
    if a[0][1][a[1]]:
        return 1
    else:
        return P[here + 1]([[a[0][0][a[1]], a[0][1]], a[0][2]])

T1340(P, here, a):
    return (a[0][0][a[1]] * a[0][1][a[1]])

T1341(P, here, a):
    v1 = primitive(0, [a[1], P[here + 1]([a[0], a[1][0]])])
    v2 = P[here + 4]([a, a[2][1]])
    v3 = P[here + 55]([P[here + 55]([[a[1][1][0]], v2]), v1])
    v4 = P[here + 58]([a[0], v3])
    return primitive(0, [[a[0], v4], []])

T1342(P, here, a):
    return P[here + 1]([a, (a[1] - a[0]), 0, []])

T1343(P, here, a):
    return concat(a[2], [(a[0][0] + a[1])])

T1344(P, here, a):
    return P[here + 1]([a, a[0][2][0], [a[0][1][1][0], []]])[0]

T1345(P, here, a):
    v1 = primitive(0, [a[0][0][1], a[2][1]])
    v2 = P[here + 1]([0, v1, [(a[0][0][0] + a[1])], a[0][0][1][0], a[0][0][1][0]])
    v3 = P[here + 24]([P[here + 32](a[2][0])[(a[0][0][0] + a[0][1][a[1]])], v2, 0])
    return [P[here + 28]([a[2][0], v3]), concat(a[2][1], [(a[0][0][0] + a[1])])]

T1346(P, here, a):
    return P[here + 1]([a[0], a[1], [[a[2], P[here + 19](a[4])]], a[3]])

T1347(P, here, a):
    return P[here + 1]([a, a[3], 0, a[2]])

T1348(P, here, a):
    if (a[1] < len(a[2])):
        return P[here + 1]([[a[0], a[2][a[1]]], a[0][1], a[2]])
    else:
        return a[2]

T1349(P, here, a):
    v1 = P[here + 15]([a[0][0][0], a[2], a[0][1][0]])
    if (P[here + 1]([v1, a[1]]) < len(a[1])):
        return a[1]
    else:
        return concat(a[1], [[v1, P[here + 5]([a[2], a[0][1][1]])]])

T1350(P, here, a):
    return P[here + 5]([a[0], a[1][0]])

T1351(P, here, a):
    return [a[1][a[2][0]]]

T1352(P, here, a):
    if (a[2][0][0] = a[0]):
        return a[2][1]
    else:
        return a[1]

T1353(P, here, a):
    v1 = a[0][1][0]
    v2 = P[here + 1]([a[0][1], a[1][1]])
    v3 = primitive(0, [[a[0][0], P[here + 1]([[v1], v2])], a[2]])
    v4 = P[here + 1]([a[0][1], P[here + 4]([len(a[1][1]), v1])])
    v5 = P[here + 7]([v4, v3[1], v1])
    v6 = P[here + 12]([P[here + 16](v5), a[2]])
    return [v5, v6]

T1354(P, here, a):
    v1 = P[here + 2]([a[0], a[1]])
    if len(v1):
        return v1[(len(v1) - 1)]
    else:
        return a[2]

T1355(P, here, a):
    if (a[2][0] = 0):
        return a[0][a[2][1]]
    else:
        if (a[2][0] = 1):
            return P[here + 8](a[1][a[2][1]])
        else:
            return P[here + 4]([a[1][a[2][1]], a[1][a[2][2]]])

T1356(P, here, a):
    return concat(a[2], [P[here - 3]([a[0][0], a[2], a[0][1][a[1]]])])

T1357(P, here, a):
    v1 = a[0][0]
    v2 = a[0][1][0]
    v3 = P[here + 2]([P[here + 10]([v1, a[0][1]]), P[here + 14]([[v2, v1], a[1][1]])])
    v4 = primitive(0, [[(v1 + v1), v3], P[here + 5]([v1, P[here + 17](v1)])])
    v5 = P[here + 23]([v1, v4])
    return primitive(0, [[v1, P[here + 2]([[v2], v5])], []])

T1358(P, here, a):
    return P[here + 1]([a[0], P[here + 4]([a[2], a[1]])])

T1359(P, here, a):
    return (a[1] + a[0])

T1360(P, here, a):
    return P[here - 8]([a[1], a[1], a[0]])

T1361(P, here, a):
    return concat(a[2], [P[here - 3]([a[0][0], a[0][1][a[1]]])])

T1362(P, here, a):
    return P[here - 12]([a[0][0], a[1], a[0][1]])

T1363(P, here, a):
    return concat(a[2], [P[here - 5]([a[0][0], a[0][1][a[1]]])])

T1364(P, here, a):
    v1 = P[here + 6]([a[0][1], a[1][1]])
    v2 = P[here + 1](a[1])
    v3 = P[here + 9]([v1, ((a[0][0] * a[0][0]) + 1), v2])
    return P[here + 33](v3[1])

T1365(P, here, a):
    if primitive(0, [a[1], a[2]]):
        return a[1]
    else:
        return [a[1][0], concat(a[1][1], [a[2]])]

T1366(P, here, a):
    if (a[1] < len(a[2][1])):
        return P[here + 1]([a[2][1][a[1]], a[0], a[2]])
    else:
        return a[2]

T1367(P, here, a):
    return P[here - 11]([a[0], a[1], P[here + 1]([P[here + 1]([a[2], a[0]]), P[here + 5](a[2])])])

T1368(P, here, a):
    return P[here + 1]([a, (len(a) - 1), 0, []])

T1369(P, here, a):
    return concat(a[2], [a[0][(a[1] + 1)]])

T1370(P, here, a):
    v1 = P[here + 1]([a[1], a[1], [a[1][0]]])
    return primitive(0, [a, [a[0], v1]])

T1371(P, here, a):
    return concat(
        a[1],
        [
            P[here + 1](
                [
                    P[here + 1]([a[0], a[2]]),
                    P[here + 1]([P[here + 5](a[0]), P[here + 5](a[2])])
                ]
            )
        ]
    )

T1372(P, here, a):
    v1 = P[here + 1](a)
    v2 = P[here + 50]([[a[1], v1[1]], a[1][0], v1[0]])
    return primitive(1, [v2, []])

T1373(P, here, a):
    v1 = P[here + 1](a[1])
    v2 = P[here + 14](v1)
    v3 = P[here + 28]([a[0], v2])
    return [v3, v1]

T1374(P, here, a):
    return P[here + 1]([a, a[1][0]])

T1375(P, here, a):
    return P[here + 1]([a[0], [a[1]]])

T1376(P, here, a):
    v1 = primitive(1, a)
    return P[here + 1]([a[0][0], v1])

T1377(P, here, a):
    return [a[0], P[here + 4]([[P[here + 1](a[0])], a[1]])]

T1378(P, here, a):
    return P[here + 1]([a, a])

T1379(P, here, a):
    if P[here + 1]([a[0], a[1]]):
        return P[here + 1]([a[1], a[0]])
    else:
        return 0

T1380(P, here, a):
    return P[here + 1]([a[0], a[1][1]])

T1381(P, here, a):
    return primitive(0, a)

T1382(P, here, a):
    v1 = P[here + 5](a)
    v2 = primitive(2, [a[0][0], v1, [a[0][0], [P[here + 1](a[0][0])]]])
    return P[here + 14]([a[0][0], v2])

T1383(P, here, a):
    if (a[0][0][a[1]] = a[1]):
        return a[0][0][a[0][1][a[1]]]
    else:
        return a[1]

T1384(P, here, a):
    v1 = P[here - 4]((a[0][0] + a[0][0]))
    return [(a[0][0] + a[0][0]), P[here + 1]([[a[0][0], a[1], v1], a[0][1]])]

T1385(P, here, a):
    return P[here + 1]([[a[0][0], a[0][1], a[1]], a[0][2]])

T1386(P, here, a):
    if (a[1] < a[0][0]):
        return a[0][2][a[1]]
    else:
        return (a[0][0] + P[here - 9]([[a[0][1], a[0][2]], (a[1] - a[0][0])]))

T1387(P, here, a):
    v1 = P[here + 1]([a[2], a[0][0], a[0][1][a[1]]])
    return P[here + 78]([a[0][0][0], v1])

T1388(P, here, a):
    v1 = P[here + 1]([a[2], a[1][1]])
    return P[here + 28]([a[0][0], a[2], v1, a[0][1]])

T1389(P, here, a):
    return P[here + 1]([a, 0, [a[0][1][0]]])

T1390(P, here, a):
    if (a[1] < len(a[2])):
        return P[here]([a[0], (a[1] + 1), P[here + 1]([a[0], a[1], a[2]])])
    else:
        return a[2]

T1391(P, here, a):
    return P[here + 1]([[a[0], a[2][a[1]]], a[0][1], a[2]])

T1392(P, here, a):
    v1 = P[here + 5]([a[0][1], a[2]])
    if P[here + 1]([[a[0][0][0], v1], a[1]]):
        return a[1]
    else:
        return concat(a[1], [v1])

T1393(P, here, a):
    return primitive(0, [a[0][0], P[here + 1]([a[0][1], P[here + 5](a[1])])])

T1394(P, here, a):
    v1 = P[here + 1]([[a[1], a[2]], a[3]])
    v2 = P[here + 42]([(a[0] + len(a[2])), v1])
    v3 = P[here + 42]([len(a[2]), []])
    return primitive(2, [a[0], v2, v3])

T1395(P, here, a):
    v1 = P[here + 4](a)
    return P[here + 30]([a[1], v1])

T1396(P, here, a):
    return P[here + 1]([[a[0][0], a[0][1], a[1]], a[0][1]])

T1397(P, here, a):
    return P[here + 1]([a[0][0], a[0][1], a[0][2], a[1]])

T1398(P, here, a):
    v1 = P[here + 9](a[2])
    v2 = P[here + 5]([a[2], a[3]])
    v3 = P[here + 5]([v2, v1])
    return P[here + 1]([[a[0], v3], a[1]])

T1399(P, here, a):
    v1 = P[here + 1]([len(a[0]), a[1]])
    return P[here + 5]([a[0], v1])

T1400(P, here, a):
    return (a[0] + a[1])

T1401(P, here, a):
    v1 = primitive(0, a)
    if P[here + 93]([v1, a[0]]):
        return [0]
    else:
        return P[here + 1](a)

T1402(P, here, a):
    v1 = P[here + 230](a)
    v2 = P[here + 1]([a[0], v1])
    v3 = P[here + 1]([a[0], []])
    v4 = P[here + 16]([v3, a[0], [v2, []]])
    v5 = primitive(0, v4[1][0])
    v6 = P[here + 82]([v5, a[0]])
    v7 = P[here + 19]([[], v4[1][0]])
    v8 = P[here + 87]([v6, len(v7[0])])
    if ((v6 + 1) < ((v8 + 1) * (v8 + 1))):
        return [2]
    else:
        v9 = P[here + 99]([[v2, v3, v6, v8], v4[1]])
        v10 = P[here + 218]([a[0], v9])
        return [1, v6, v8, len(v4[1]), v10]

T1403(P, here, a):
    v1 = primitive(0, a[2][0])
    if (v1 = 1):
        return a[2]
    else:
        v2 = P[here + 280](a[2][0])
        v3 = P[here + 1]([a[2][0][0], v2])
        v4 = primitive(4, [a[2][0], v3])
        v5 = P[here + 1]([a[2][0][0], v4])
        return [v5, concat(a[2][1], [v3])]

T1404(P, here, a):
    return P[here - 10]([a[0][0], a[1], a[2]])

T1405(P, here, a):
    v1 = P[here + 2](a[1])
    v2 = P[here + 34](a[1][0])
    v3 = P[here + 37]([v1, v2])
    v4 = P[here + 40]([v3, a[1][1]])
    v5 = P[here + 56]([len(v3), v4])
    return [v3, v5, a[1]]

T1406(P, here, a):
    return (a[0][a[1]] = a[0][0])

T1407(P, here, a):
    v1 = a[0][1][a[1]]
    if P[here - 38]([a[0][0], v1]):
        return concat(a[2], [v1])
    else:
        return a[2]

T1408(P, here, a):
    return P[here + 5]([a[0], P[here + 1]([a[1], a[0]])])

T1409(P, here, a):
    return P[here + 1]([0, a[0], a[1], [2, 1]])[0]

T1410(P, here, a):
    return P[here + 1]([a, a[2], 0, a[3]])

T1411(P, here, a):
    if (a[2][1] < a[0][1]):
        return [(a[2][0] + 1), P[here + 1]([a[0][0], a[2][0], a[2][1]])]
    else:
        return a[2]

T1412(P, here, a):
    return (a[2] * (a[1] + 1))

T1413(P, here, a):
    return P[here + 1]([a[0], a[1], a[0], [0, 1]])[0]

T1414(P, here, a):
    return ((a[2] * (a[0] - a[1])) div (a[1] + 1))

T1415(P, here, a):
    v1 = P[here + 1](a[1])
    v2 = P[here + 4]([a[0], a[1], (1 + v1[0])])
    return (a[0] < v2)

T1416(P, here, a):
    return P[here + 1]([a, (a + 4), 0, [0, 1]])

T1417(P, here, a):
    if (a[0] < (2 * a[2][1])):
        return a[2]
    else:
        return [(a[2][0] + 1), (2 * a[2][1])]

T1418(P, here, a):
    return P[here + 1]([(a[0] + 1), a[1], a[2], 1])

T1419(P, here, a):
    if a[2]:
        return P[here](
            [
                a[0],
                (if (a[0] < (a[1] * a[1])) then a[0] else (a[1] * a[1])),
                (a[2] div 2),
                if_value(
                    (a[2] mod 2),
                    (if (a[0] < (a[3] * a[1])) then a[0] else (a[3] * a[1])),
                    a[3]
                )
            ]
        )
    else:
        return a[3]

T1420(P, here, a):
    v1 = P[here + 1]([[], a[1]])
    return P[here + 64]([a[0], v1])

T1421(P, here, a):
    v1 = primitive(5, [a[1][1], a[0][2], a[0][3]])
    v2 = primitive(4, [a[0][0], a[1][2]])
    v3 = P[here + 1]([a[0][0][0], v2])
    v4 = P[here + 8](v3)
    v5 = P[here + 40]([v4, a[1][0]])
    v6 = P[here + 44]([v5, v4])
    return P[here + 40]([v1, v6])

T1422(P, here, a):
    return P[here + 1]([a[1], P[here + 9](a[0])])

T1423(P, here, a):
    return a[1][a[0]]

T1424(P, here, a):
    v1 = primitive(1, [a, [0]])
    v2 = P[here + 10]([a[0], v1])
    v3 = P[here + 1]([[a, v2], a[0], [[], 0]])
    return v3[0]

T1425(P, here, a):
    v1 = primitive(1, [a[0][0], [0, a[1]]])
    v2 = P[here + 6]([a[0][0][0], v1])
    return P[here + 1]([[a[0][0], a[0][1], v2], a[0][0][0], a[2]])

T1426(P, here, a):
    v1 = P[here + 10]([a[0][2], a[1]])
    v2 = primitive(1, [a[0][1], v1])
    v3 = P[here + 2]([a[0][0][0], v2])
    v4 = primitive(3, v3)
    return P[here + 1]([a[0][0], v4, a[2]])

T1427(P, here, a):
    v1 = P[here + 1]([a[0][0], a[1]])
    v2 = primitive(2, [a[0], v1])
    v3 = P[here + 1]([a[0][0], v2])
    v4 = primitive(0, v3)
    return P[here + 8]([a[2], v2, v4])

T1428(P, here, a):
    if ((1 < a[2]) * ((a[0][1] = 0) + (a[2] < a[0][1]))):
        return [a[1], a[2]]
    else:
        return a[0]

T1429(P, here, a):
    v1 = P[here + 2](a[0])
    v2 = P[here + 34](a[0][0])
    return P[here + 37]([[v1, a[1]], v2])

T1430(P, here, a):
    return (a[0][0][a[1]] = a[0][0][a[0][1]])

T1431(P, here, a):
    v1 = primitive(1, [a, [0]])
    v2 = P[here + 6]([a[0], v1])
    v3 = P[here + 1]([[a, v2], a[0], [[], 0]])
    return v3[0]

T1432(P, here, a):
    v1 = P[here + 10]([a[0][1], a[1]])
    v2 = primitive(1, [a[0][1], v1])
    return P[here + 1]([a[0][0], v2, a[2]])

T1433(P, here, a):
    return P[here + 2](a)

T1434(P, here, a):
    v1 = P[here + 230](a)
    v2 = P[here + 1]([a[0], v1])
    v3 = P[here + 1]([a[0], []])
    v4 = P[here + 16]([v3, a[0], [v2, []]])
    v5 = primitive(0, v4[1][0])
    v6 = P[here + 82]([v5, a[0]])
    v7 = P[here + 19]([[], v4[1][0]])
    v8 = P[here + 87]([v6, len(v7[0])])
    if 0:
        return [2]
    else:
        v9 = P[here + 99]([[v2, v3, v6, v8], v4[1]])
        v10 = P[here + 218]([a[0], v9])
        return [1, v6, v8, len(v4[1]), v10]

T1435(P, here, a):
    if P[here + 24]([1, a[2]]):
        return P[here + 1](a)
    else:
        return [a[1], a[0]]

T1436(P, here, a):
    v1 = P[here + 36](a[0])
    v2 = P[here + 28]([1, a[2]])
    v3 = P[here + 32]([v1[v2], v1])
    if (P[here + 23]([1, v3]) = P[here + 23]([1, a[2]])):
        return P[here + 2](a)
    else:
        return P[here + 1]([a[0], a[1], a[2], v3])

T1437(P, here, a):
    v1 = P[here - 2]([a[0], a[1], a[3]])
    if len(v1):
        return P[here - 2]([v1[1], v1[0], P[here + 67]([[a[2], a[3]], P[here + 70](len(a[2]))])])
    else:
        return v1

T1438(P, here, a):
    if (P[here + 21]([1, a[2]]) = 1):
        return P[here + 1](a)
    else:
        return P[here + 2](a)

T1439(P, here, a):
    v1 = P[here + 25]([1, a[2]])
    v2 = (len(a[1]) div 2)
    v3 = (v2 + v1)
    v4 = P[here + 71](a[1])[(v2 + a[1][v1])]
    v5 = P[here + 87]([0, a[0][1], [v3], len(a[1]), len(a[1])])
    v6 = P[here + 110]([v4, v5])
    if (v6 < len(v5)):
        return [P[here + 83]([a[1], v5[v6][1]]), P[here + 113]([a[0], [v3]])]
    else:
        return []

T1440(P, here, a):
    v1 = P[here + 120](a[2])
    v2 = P[here + 128]([v1, len(a[2])])
    v3 = P[here + 142]([[v1, v2], a[0][1]])
    v4 = P[here + 145]([len(v1), v3])
    v5 = primitive(2, v4)
    v6 = P[here + 152]([concat(v5, [len(v1)]), v2])
    v7 = P[here + 156]([v6, a[2]])[2]
    v8 = P[here + 180]([a[0], v7])
    v9 = P[here + 201](
        [
            0,
            a[0][1],
            v6,
            mul(
                mul(
                    mul(
                        mul(
                            mul(
                                mul(
                                    mul(
                                        mul(
                                            mul(
                                                mul(
                                                    mul(
                                                        mul(
                                                            mul(
                                                                mul(
                                                                    mul(
                                                                        mul(
                                                                            mul(
                                                                                mul(
                                                                                    mul(
                                                                                        mul(
                                                                                            mul(
                                                                                                mul(
                                                                                                    mul(
                                                                                                        mul(
                                                                                                            1,
                                                                                                            add(
                                                                                                                len(
                                                                                                                    at(
                                                                                                                        a,
                                                                                                                        1
                                                                                                                    )
                                                                                                                ),
                                                                                                                1
                                                                                                            )
                                                                                                        ),
                                                                                                        add(
                                                                                                            len(
                                                                                                                at(
                                                                                                                    a,
                                                                                                                    1
                                                                                                                )
                                                                                                            ),
                                                                                                            1
                                                                                                        )
                                                                                                    ),
                                                                                                    add(
                                                                                                        len(
                                                                                                            at(
                                                                                                                a,
                                                                                                                1
                                                                                                            )
                                                                                                        ),
                                                                                                        1
                                                                                                    )
                                                                                                ),
                                                                                                add(
                                                                                                    len(
                                                                                                        at(
                                                                                                            a,
                                                                                                            1
                                                                                                        )
                                                                                                    ),
                                                                                                    1
                                                                                                )
                                                                                            ),
                                                                                            add(
                                                                                                len(
                                                                                                    at(
                                                                                                        a,
                                                                                                        1
                                                                                                    )
                                                                                                ),
                                                                                                1
                                                                                            )
                                                                                        ),
                                                                                        add(
                                                                                            len(
                                                                                                at(
                                                                                                    a,
                                                                                                    1
                                                                                                )
                                                                                            ),
                                                                                            1
                                                                                        )
                                                                                    ),
                                                                                    add(
                                                                                        len(
                                                                                            at(
                                                                                                a,
                                                                                                1
                                                                                            )
                                                                                        ),
                                                                                        1
                                                                                    )
                                                                                ),
                                                                                (len(a[1]) + 1)
                                                                            ),
                                                                            (len(a[1]) + 1)
                                                                        ),
                                                                        (len(a[1]) + 1)
                                                                    ),
                                                                    (len(a[1]) + 1)
                                                                ),
                                                                (len(a[1]) + 1)
                                                            ),
                                                            (len(a[1]) + 1)
                                                        ),
                                                        (len(a[1]) + 1)
                                                    ),
                                                    (len(a[1]) + 1)
                                                ),
                                                (len(a[1]) + 1)
                                            ),
                                            (len(a[1]) + 1)
                                        ),
                                        (len(a[1]) + 1)
                                    ),
                                    (len(a[1]) + 1)
                                ),
                                (len(a[1]) + 1)
                            ),
                            (len(a[1]) + 1)
                        ),
                        (len(a[1]) + 1)
                    ),
                    (len(a[1]) + 1)
                ),
                (len(a[1]) + 1)
            ),
            len(a[1])
        ]
    )
    return P[here + 2](P[here + 236]([[v8, a[1], a[2]], v9]))

T1441(P, here, a):
    return P[here - 6]([a[0][0], P[here + 81]([a[0][1], a[1][1]]), a[0][2]])

T1442(P, here, a):
    v1 = P[here + 237]([0, a])
    if len(v1):
        v2 = v1[0]
        v3 = P[here + 68](v2[0])
        v4 = P[here + 240]([v3, v1])
        v5 = P[here + 143]([len(v3), P[here + 243]([v2[1][1], v4])])
        return [v2[0], P[here + 110]([v5, []])]
    else:
        return []

T1443(P, here, a):
    return (0 < len(a[1]))

T1444(P, here, a):
    return P[here + 78]([a[0], a[1][0]])

T1445(P, here, a):
    return (a[0][0][a[1]] - a[0][1][a[1]])

T1446(P, here, a):
    return (a[1][0][0] = a[0])

T1447(P, here, a):
    v1 = a[0][0]
    v2 = P[here + 60](v1)
    v3 = P[here + 238]([P[here + 247]([[v2, v1], a[0][1]]), P[here + 250]([[v2, v1], a[1][1]])])
    v4 = P[here + 105]([[(v1 + v1), v3], []])
    v5 = P[here + 4]([P[here + 63](a[2]), v2, v1])
    v6 = P[here - 12]([v4, v5, P[here + 253]([v1, P[here + 60]((v1 + v1))])])
    if len(v6):
        v7 = P[here + 241]([v1, v6[0]])
        return [P[here + 63](v7), primitive(0, [[v1, P[here + 244]([v1, v6[1][1]])], []])]
    else:
        return 0

T1448(P, here, a):
    return P[here + 3]([a[1], a[0][0], a[0][1]])

T1449(P, here, a):
    return P[here + 2]([a[0][0], a[1], a[0][1]])

T1450(P, here, a):
    return (a[1] < a[0])

T1451(P, here, a):
    return concat(a[2], [P[here - 61]([a[0][0], a[0][1][a[1]]])])

T1452(P, here, a):
    if (a[2] < a[1]):
        return a[2]
    else:
        if P[here - 105]([a[0][0], a[0][1][a[1]]]):
            return a[1]
        else:
            return (a[1] + 1)

T1453(P, here, a):
    v1 = primitive(0, a)
    return P[here + 1]([a[0][0], v1])

T1454(P, here, a):
    return P[here + 4]([a, P[here + 1](len(a))])

T1455(P, here, a):
    return P[here + 1]([a[0], P[here - 7](a[1])])

T1456(P, here, a):
    return P[here + 1]([a[0][1], P[here + 1]([a[1], a[0][0]])])

T1457(P, here, a):
    v1 = P[here + 5](len(a[0]))
    v2 = P[here + 8]([[a[0], a[1], len(a[0])], v1])
    v3 = P[here + 11]([v2, v1])
    v4 = P[here + 14]([[a[1], v3], v1])
    v5 = P[here + 17]([[a[1], v3, v4], v1])
    return [v5, v4, v3]

T1458(P, here, a):
    if a[0][1][a[1]]:
        return a[0][0][a[1]]
    else:
        return a[0][2]

T1459(P, here, a):
    return P[here + 18]([a[0][a[1]], a[0]])

T1460(P, here, a):
    if a[0][0][a[1]]:
        return (a[0][1][a[1]] = a[1])
    else:
        return 0

T1461(P, here, a):
    if a[0][0][a[1]]:
        return P[here + 16]([a[0][1][a[1]], a[0][2]])
    else:
        return len(a[0][2])

T1462(P, here, a):
    return concat(a[2], [P[here - 9]([a[0][0], a[0][1][a[1]]])])

T1463(P, here, a):
    return concat(a[2], [P[here - 11]([a[0][0], a[0][1][a[1]]])])

T1464(P, here, a):
    v1 = a[0][1][a[1]]
    if P[here - 13]([a[0][0], v1]):
        return concat(a[2], [v1])
    else:
        return a[2]

T1465(P, here, a):
    return concat(a[2], [P[here - 15]([a[0][0], a[0][1][a[1]]])])

T1466(P, here, a):
    v1 = P[here + 5](a)
    v2 = primitive(1, [a[0][0], v1, [a[0][0], [P[here + 1](a[0][0])]]])
    return P[here + 14]([a[0][0], v2])

T1467(P, here, a):
    return P[here - 10]([a[2], P[here + 1](a[1])])

T1468(P, here, a):
    return concat(a[2], [P[here - 237]([a[0][0], a[0][1][a[1]]])])

T1469(P, here, a):
    v1 = a[0][1][a[1]]
    if P[here - 238]([a[0][0], v1]):
        return concat(a[2], [v1])
    else:
        return a[2]

T1470(P, here, a):
    return concat(a[2], [P[here - 240]([a[0][0], a[0][1][a[1]]])])

T1471(P, here, a):
    return concat(a[2], [P[here - 248]([a[0][0], a[0][1][a[1]]])])

T1472(P, here, a):
    return concat(a[2], [P[here - 250]([a[0][0], a[0][1][a[1]]])])

T1473(P, here, a):
    return concat(a[2], [P[here - 252]([a[0][0], a[0][1][a[1]]])])

T1474(P, here, a):
    if (a[1] < len(a[0])):
        v1 = P[here]([a[0], (a[1] + 1)])
        return ((v1 * 2) + a[0][a[1]])
    else:
        return 0

T1475(P, here, a):
    if a[0]:
        return P[here]([(a[0] div 2), concat(a[1], [(a[0] mod 2)])])
    else:
        return a[1]

T1476(P, here, a):
    v1 = P[here - 2]([a[1], 0])
    if a[0]:
        return [0, v1]
    else:
        return [v1, 0]

T1477(P, here, a):
    return [(0 < a[1]), P[here - 2]([(a[0] + a[1]), []])]

T1478(P, here, a):
    return [(a[0] - a[1]), (a[1] - a[0])]

T1479(P, here, a):
    return P[here - 1]([(a[0][0] + a[1][0]), (a[0][1] + a[1][1])])

T1480(P, here, a):
    return P[here - 2]([(a[0][0] + a[1][1]), (a[0][1] + a[1][0])])

T1481(P, here, a):
    return P[here - 3](
        [
            ((a[0][0] * a[1][0]) + (a[0][1] * a[1][1])),
            ((a[0][0] * a[1][1]) + (a[0][1] * a[1][0]))
        ]
    )

T1482(P, here, a):
    if (a[1][0] + a[1][1]):
        if a[0][1]:
            if a[1][1]:
                return [(((a[0][1] - 1) div (a[1][0] + a[1][1])) + 1), 0]
            else:
                return [0, (((a[0][1] - 1) div (a[1][0] + a[1][1])) + 1)]
        else:
            if a[1][1]:
                return [0, (a[0][0] div (a[1][0] + a[1][1]))]
            else:
                return [(a[0][0] div (a[1][0] + a[1][1])), 0]
    else:
        return [0, 0]

T1483(P, here, a):
    if (a[1][0] + a[1][1]):
        if a[0][1]:
            return [(((a[1][0] + a[1][1]) - 1) - ((a[0][1] - 1) mod (a[1][0] + a[1][1]))), 0]
        else:
            return [(a[0][0] mod (a[1][0] + a[1][1])), 0]
    else:
        return a[0]

T1484(P, here, a):
    return ((a[0][0] + a[1][1]) < (a[1][0] + a[0][1]))

T1485(P, here, a):
    v1 = P[here - 9](a[0])
    v2 = P[here - 9](a[1])
    v3 = P[here - 6]([v1, v2])
    return P[here - 8](v3)

T1486(P, here, a):
    v1 = P[here - 10](a[0])
    v2 = P[here - 10](a[1])
    v3 = P[here - 6]([v1, v2])
    return P[here - 9](v3)

T1487(P, here, a):
    v1 = P[here - 11](a[0])
    v2 = P[here - 11](a[1])
    v3 = P[here - 6]([v1, v2])
    return P[here - 10](v3)

T1488(P, here, a):
    v1 = P[here - 12](a[0])
    v2 = P[here - 12](a[1])
    v3 = P[here - 6]([v1, v2])
    return P[here - 11](v3)

T1489(P, here, a):
    v1 = P[here - 13](a[0])
    v2 = P[here - 13](a[1])
    v3 = P[here - 6]([v1, v2])
    return P[here - 12](v3)

T1490(P, here, a):
    v1 = P[here - 14](a[0])
    v2 = P[here - 14](a[1])
    return P[here - 6]([v1, v2])

T1491(P, here, a):
    return P[here + 1]([a[0], a[1], a[2], [[], [0, [1]], a[2]]])

T1492(P, here, a):
    return P[here + 1]([a, a[1], 0, a[3]])

T1493(P, here, a):
    v1 = P[here + 1]([a[2][2], a[1], a[0][0]])
    if v1:
        v2 = (v1 - 1)
        return [
            concat(a[2][0], [v2]),
            a[2][2][v2][a[1]],
            P[here + 4]([[a[2][2], v2, a[1], a[2][1]], a[0][0], a[0][1]])
        ]
    else:
        return a[2]

T1494(P, here, a):
    return P[here + 1]([a, a[2], 0, 0])

T1495(P, here, a):
    if a[2]:
        return a[2]
    else:
        if len(a[0][0][a[1]][a[0][1]][1]):
            return (a[1] + 1)
        else:
            return 0

T1496(P, here, a):
    return P[here + 1]([a, a[1]])

T1497(P, here, a):
    v1 = P[here + 1](a[1])
    return P[here + 4]([a[0], v1])

T1498(P, here, a):
    return P[here + 1]([a, a[0][2]])

T1499(P, here, a):
    return P[here - 27](
        [
            P[here - 29](
                [
                    P[here - 28](
                        [
                            a[0][0][0][0][a[0][0][0][1]][a[0][0][0][2]],
                            a[0][0][0][0][a[0][1]][a[1]]
                        ]
                    ),
                    P[here - 28](
                        [
                            a[0][0][0][0][a[0][1]][a[0][0][0][2]],
                            a[0][0][0][0][a[0][0][0][1]][a[1]]
                        ]
                    )
                ]
            ),
            a[0][0][0][3]
        ]
    )

T1500(P, here, a):
    return P[here + 1]([a[0], a[2], a[1]])

T1501(P, here, a):
    v1 = P[here - 47](a[2])
    return (a[1] + (v1[0] + v1[1]))

T1502(P, here, a):
    return (a[1] * a[0])

T1503(P, here, a):
    return P[here + 4]([a[0], P[here + 1](a[1])])

T1504(P, here, a):
    return (P[here + 1]([a[1], a[0]]) = 0)

T1505(P, here, a):
    return P[here - 68](
        [
            if_value(
                (a[0][1] < a[0][0][0][4]),
                if_value(
                    (a[1] < a[0][0][0][4]),
                    if_value(
                        (a[1] < a[0][0][0][5]),
                        a[0][0][0][0][a[0][1]][a[1]],
                        if_value(
                            (a[0][0][0][1][(a[1] - a[0][0][0][5])] = a[0][1]),
                            [0, [1]],
                            [0, []]
                        )
                    ),
                    (if ((a[1] - a[0][0][0][4]) = a[0][1]) then [0, [1]] else [0, []])
                ),
                if_value(
                    (a[1] < a[0][0][0][4]),
                    [0, []],
                    if_value(
                        ((a[1] - a[0][0][0][4]) = (a[0][1] - a[0][0][0][4])),
                        a[0][0][0][2],
                        [0, []]
                    )
                )
            ),
            a[0][0][0][3]
        ]
    )

T1506(P, here, a):
    return P[here + 1](a)[0]

T1507(P, here, a):
    return P[here + 1]([a, a[1], 0, [[], a[2]]])

T1508(P, here, a):
    return P[here + 1]([[a[1], a[0][0], a[0][1]], a[2][0], a[2][1]])

T1509(P, here, a):
    v1 = P[here + 1]([a[0], a[2], [P[here + 5](a[0]), []]])
    return [concat(P[here + 14]([[a[0][0], a[0][1], v1[0]], a[1]]), [v1[0]]), v1[1]]

T1510(P, here, a):
    v1 = P[here + 13]([a[0][0], a[0][1], a[1][0], a[2]])
    return [v1[0], concat(a[1][1], [v1[1]])]

T1511(P, here, a):
    return P[here + 1]([a, a[2]])

T1512(P, here, a):
    if (a[1] = a[0][0]):
        return a[0][1]
    else:
        return [0, []]

T1513(P, here, a):
    return concat(a[2], [P[here + 2]([a[0][0], a[0][1][a[1]]])])

T1514(P, here, a):
    v1 = a[3][a[0]]
    if len(v1[1]):
        return P[here]([a[0], a[1], a[3], P[here + 2]([a, P[here - 91]([a[2][a[0]], v1])])])
    else:
        return [a[2], a[3]]

T1515(P, here, a):
    return P[here + 1](
        [[a[0][0], a[0][1], a[1], a[0][2]], P[here - 92]([a[1][a[0][0]], a[0][2][a[0][0]]])]
    )

T1516(P, here, a):
    return P[here + 1]([a, len(a[0][2])])

T1517(P, here, a):
    v1 = P[here - 103]([a[0][0][2][a[1]], P[here - 102]([a[0][1], a[0][0][3][a[1]]])])
    if (a[0][0][0] < a[1]):
        return P[here - 100]([v1, a[0][0][1]])
    else:
        return v1

T1518(P, here, a):
    v1 = a[0][0][0][0][a[0][1]][(a[0][0][0][2] + a[1])]
    if P[here - 116]([P[here - 121]([v1, v1]), a[0][0][0][1]]):
        return v1
    else:
        return P[here - 120]([v1, a[0][0][0][1]])

T1519(P, here, a):
    return a[0][0][0][0][a[0][1]][a[1]]

T1520(P, here, a):
    v1 = P[here - 108]([0, a[2], 0])
    v2 = (v1 + 1)
    v3 = P[here - 100]([(a[0] * v2), a[2], 1])
    v4 = (((2 * a[0]) * v3) + 1)
    v5 = P[here - 148](a[3])
    v6 = ((v5[0] + v5[1]) * v4)
    return [P[here - 147]([v4, 0]), P[here - 147]([v6, 0])]

T1521(P, here, a):
    v1 = P[here - 133](a)
    v2 = P[here - 1]([a[0], a[1], a[2], v1[1]])
    v3 = P[here - 97]([v1[0], a[0]])
    v4 = (a[0] + a[0])
    v5 = P[here - 84]([[a[2], v3, v2[0], v2[1], a[0], a[1]], v4, v4])
    v6 = P[here - 67]([v2[1], v4, v5])
    v7 = P[here - 35]([[v6, v2[0], a[0]], a[0], a[0]])
    v8 = P[here - 18]([[v6, v2[0], a[0]], a[0], a[1]])
    return [v7, v8]

T1522(P, here, a):
    return a[0][0][0][0][a[1]][a[0][1]]

T1523(P, here, a):
    if (a[0][1] = a[0][0][0][4]):
        if (a[1] = a[0][0][0][4]):
            return a[0][0][0][0]
        else:
            if (a[1] = a[0][0][0][5]):
                return a[0][0][0][1]
            else:
                return [0, []]
    else:
        if (a[0][1] = a[0][0][0][5]):
            if (a[1] = a[0][0][0][4]):
                return a[0][0][0][2]
            else:
                if (a[1] = a[0][0][0][5]):
                    return a[0][0][0][3]
                else:
                    return [0, []]
        else:
            if (a[0][1] = a[1]):
                return [0, [1]]
            else:
                return [0, []]

T1524(P, here, a):
    return P[here + 1]([a[0][0], a[1], a[0][1]])

T1525(P, here, a):
    return concat(
        a[2],
        [(let v1 = P[here + 1]([a[1], a[0][2]]) in P[here + 5]([a[0][1], v1, [0, []]]))]
    )

T1526(P, here, a):
    return P[here + 1]([a, len(a[0]), 0, a[2]])

T1527(P, here, a):
    v1 = P[here + 14]([a[0][0][a[1]], a[0][1][a[1]]])
    return P[here + 12]([a[2], v1])

T1528(P, here, a):
    v1 = P[here - 69]([[a[2][0]], a[0][0], a[0][0]])
    v2 = P[here - 70]([a[0][0], a[0][0], v1])
    v3 = P[here - 69]([[a[2][2]], a[0][0], a[0][0]])
    v4 = P[here - 35]([[a[0][0], v3], v2[0]])
    v5 = P[here - 69]([[a[2][1]], a[0][0], a[0][0]])
    return [v2[1], v4, v5]

T1529(P, here, a):
    v1 = (a[1] div a[0][0])
    v2 = (a[1] mod a[0][0])
    if (v1 < v2):
        v3 = a[2][0]
        v4 = P[here + 1]([v3[v1][v1], v3[v2][v2], v1, v2])
        v5 = P[here - 56]([v4[0], a[0][0], a[0][0]])
        v6 = P[here - 56]([v4[1], a[0][0], a[0][0]])
        v7 = P[here - 39]([[a[0][0], v3], v5])
        return [
            P[here - 39]([[a[0][0], v6], v7]),
            P[here - 39]([[a[0][0], a[2][1]], v5]),
            P[here - 39]([[a[0][0], v6], a[2][2]])
        ]
    else:
        return a[2]

T1530(P, here, a):
    v1 = P[here - 75]([2, 1, [[a[0]], [a[1]]]])
    v2 = v1[0][0][0]
    v3 = v1[0][0][1]
    v4 = v1[1][0][0]
    v5 = P[here - 212]([a[0], v4])
    v6 = P[here - 212]([a[1], v4])
    v7 = P[here - 214]([[0, []], v6])
    v8 = P[here - 213]([v3, v6])
    v9 = P[here - 214]([[0, []], v8])
    v10 = P[here - 213]([v2, v5])
    return [[v2, v3, v7, v5, a[2], a[3]], [[0, [1]], v9, [0, [1]], v10, a[2], a[3]]]

T1531(P, here, a):
    v1 = [a[0]]
    v2 = P[here - 58]([[[0, [1]], [0, []], [0, []], [0, [1]], a[0], a[0]], a[0], a[0]])
    v3 = P[here - 77]([a[0], a[0], a[1], [0, [1]]])
    v4 = (2 * (((a[0] + 1) * len(v3[0][1])) + 1))
    v5 = P[here - 9]([v1, v4, [a[1], v2, v2]])
    v6 = P[here - 5]([v1, (a[0] * a[0]), v5])
    return [v6[1], v6[0], v6[2]]

T1532(P, here, a):
    v1 = len(a[3])
    v2 = (P[here + 20000]([0, P[here + 10000](a[0][0]), 1]) - 2)
    v3 = P[here + 40000](v1)
    v4 = P[here + 50000]([v1, 0])
    v5 = P[here + 60000]([[a[1], v4, v2, v1], a[2]])
    v6 = P[here + 90000](a[0])
    v7 = P[here + 110000]([[a[0], v5, [a[1], v4, v2, v3]], v6, [], v3, a[3], a[3]])
    return P[here + 100000](v7[2][1])

T1533(P, here, a):
    return P[here + 9998]([a[0][0], a[2], a[0][1][a[1]]])

T1534(P, here, a):
    return (a[1] * (a[2] + 1))

T1535(P, here, a):
    return P[here + 1]([a, P[here + 7](a)])

T1536(P, here, a):
    return concat(a[2], [(a[1] = a[0][1])])

T1537(P, here, a):
    return concat(a[2], [P[here + 9998]([a[0][0], a[0][1][a[1]]])])

T1538(P, here, a):
    return [a[0][0], a[0][1], a[0][2], P[here + 10000]([a[1], a[0][3]])]

T1539(P, here, a):
    return P[here + 1]([a[0], P[here + 9](a[1])])

T1540(P, here, a):
    v1 = P[here + 10000](a)
    if v1[0]:
        return P[here + 40000](P[here + 3]([[a, v1], v1[1]]))
    else:
        return v1[1]

T1541(P, here, a):
    if (len(a[2]) - a[3][3]):
        v1 = P[here - 1]([a[0], a[3][0], a[2][a[3][3]], a[3][1], a[1], a[3][2]])
        if v1[0]:
            v2 = P[here + 19999]([a[0], v1[1], a[3][2]])
            v3 = P[here]([a[0], a[1], a[2], [v1[2], a[2][a[3][3]], v2, (a[3][3] + 1)]])
            if v3[0]:
                return [1, P[here + 29999]([v1[1], v3[1]]), v3[2]]
            else:
                return [0]
        else:
            return [0]
    else:
        return [1, a[3][0][1][0], a[3][0]]

T1542(P, here, a):
    v1 = P[here + 19998]([a[0][0][0], a[1], a[0][0][5]])
    v2 = P[here - 1]([a[0][0][0], a[0][0][4], a[0][1][3], [a[0][1][2], a[0][0][3], v1, 0]])
    if v2[0]:
        return [1, P[here + 29998]([a[1], v2[1]]), v2[2]]
    else:
        return [0]

T1543(P, here, a):
    v1 = P[here + 140000](a)
    if (v1[2] < 2):
        if v1[2]:
            return P[here + 150000]([a, v1[1][0][0]])
        else:
            return [0, [1, a[1][1][0], a[1]]]
    else:
        v2 = P[here + 180000]([v1, [a[1][0], [a[1][1][0]]], [], [a[1][0], [a[1][1][0]]], []])
        if P[here + 240000]([v2, a[1]]):
            return P[here + 160000](v1)
        else:
            return P[here + 170000]([v1, [a[1][0], [a[1][1][0]]]])

T1544(P, here, a):
    v1 = P[here + 50000]([a[0], P[here + 30000](a[1])])
    return P[here + 40003]([[v1[0], v1[3], v1[1]], a[2]])

T1545(P, here, a):
    v1 = P[here + 40000]([0, a])
    if (len(a) - v1):
        v2 = a[v1]
        v3 = P[here + 50000](v2[1])
        return [
            1,
            v2[1],
            P[here + 90000](
                P[here + 80000](
                    [
                        v2[2][0],
                        P[here + 70000]([v2[2][1], P[here + 60000]([[v3, v2[1]], a])])
                    ]
                )
            )
        ]
    else:
        return [0]

T1546(P, here, a):
    return P[here + 1]([[a[0][0], a[1]], a[0][1], [0, a[0][2]]])[1]

T1547(P, here, a):
    return [(a[1][0] + 1), P[here + 1]([a[0][0], 1, a[0][1][a[1][0]], a[1][1], a[2]])]

T1548(P, here, a):
    v1 = P[here + 2](len(a[3]))
    return P[here + 5]([a, v1])

T1549(P, here, a):
    return (((a[0][1] * a[0][3][a[1]]) + (a[0][2] * a[0][4][a[1]])) mod a[0][0])

T1550(P, here, a):
    return concat(a[2], [P[here - 6]([a[0][0], a[0][1][a[1]]])])

T1551(P, here, a):
    v1 = P[here + 1]([a[0][0], a[1]])
    return P[here + 2]([a[0][1], v1[1], a[0][2]])

T1552(P, here, a):
    return primitive(5, a)

T1553(P, here, a):
    if (a[2][0] = 0):
        return a[0][a[2][1]]
    else:
        if (a[2][0] = 1):
            return P[here + 2659999](a[1][a[2][1]])
        else:
            return P[here + 2659997]([a[1][a[2][1]], a[1][a[2][2]]])

T1554(P, here, a):
    return a[1][0]

T1555(P, here, a):
    if a[1][0]:
        return P[here + 39997]([a[0][0], a[1][1]])
    else:
        return P[here + 39997]([a[0][0], a[0][1]])

T1556(P, here, a):
    v1 = P[here + 2]([a[0][2][0], len(a[0][2][1]), a[2], a[3]])
    v2 = P[here + 97]([[a[0], v1], a[1][1]])
    return [a, v1, len(v1[2]), v2]

T1557(P, here, a):
    return P[here + 99]([a[0][1], P[here - 80001]([a[0][0], a[1]])[3]])

T1558(P, here, a):
    v1 = P[here + 1]([a[0], a[2], a[3]])
    return [
        [a[0], a[1], P[here + 46]([a[1], 0]), P[here + 46]([len(v1), 0])],
        a[2],
        v1,
        P[here + 49]([a[0], a[2], v1])
    ]

T1559(P, here, a):
    v1 = P[here + 1]([a[0], P[here + 35]([a[1], a[2]])])
    v2 = len(P[here + 1]([a[0], a[1]]))
    return P[here + 38]([[v1, v2], P[here + 42]((len(v1) - v2))])

T1560(P, here, a):
    return P[here + 5]([a[0], P[here + 1]([0, a[1]]), [[], []]])[0]

T1561(P, here, a):
    return [a[1], []]

T1562(P, here, a):
    v1 = P[here + 1]([a[0], a[1][0], a[2]])
    if v1[0]:
        return [v1[1], a[1][1]]
    else:
        return [a[1][0], concat(a[1][1], [v1[1]])]

T1563(P, here, a):
    v1 = P[here + 13](a)
    v2 = P[here + 10]([0, v1[0]])
    if (v2 < len(v1[0])):
        v3 = P[here + 3]([a[0], v1[0][v2]])
        return [
            1,
            concat(
                a[1],
                [
                    [
                        v2,
                        P[here + 17]([a[0], v3, 0, v1[0], v1[0]]),
                        P[here + 17]([a[0], v3, 0, v1[1], v1[1]])
                    ]
                ]
            )
        ]
    else:
        return [0, v1[1]]

T1564(P, here, a):
    return (0 < a[1])

T1565(P, here, a):
    return (((a[1] * a[0][1]) mod a[0][0]) = 1)

T1566(P, here, a):
    v1 = P[here + 1](a[0])
    return P[here + 4]([a, v1])

T1567(P, here, a):
    if (a[2] < a[1]):
        return a[2]
    else:
        if P[here - 7]([a[0][0], a[0][1][a[1]]]):
            return a[1]
        else:
            return (a[1] + 1)

T1568(P, here, a):
    if (a[2] < a[1]):
        return a[2]
    else:
        if P[here - 11]([a[0][0], a[0][1][a[1]]]):
            return a[1]
        else:
            return (a[1] + 1)

T1569(P, here, a):
    v1 = a[1][0][a[2][0]]
    v2 = (a[0] - v1)
    return [
        P[here + 1]([a[0], 1, v2, a[1][0], a[2][1]]),
        P[here + 1]([a[0], 1, v2, a[1][1], a[2][2]])
    ]

T1570(P, here, a):
    return a[0][0][(a[0][1] + a[1])][1]

T1571(P, here, a):
    return at(
        P[here + 17](
            [
                a[0],
                P[here + 4](
                    [
                        P[here + 7]([P[here + 1]([len(a[2]), 0]), a[1]]),
                        P[here + 11]([len(a[2]), a[2]])
                    ]
                ),
                [[], []]
            ]
        ),
        0
    )

T1572(P, here, a):
    return [a[1], a[0]]

T1573(P, here, a):
    return concat(a[2], [[a[0][1][a[1]], P[here + 1]([a[0][0], a[1]])]])

T1574(P, here, a):
    return concat(a[2], [P[here - 98]([a[0][0], a[0][1][a[1]]])])

T1575(P, here, a):
    return P[here + 1]([a[0], P[here + 17]([[a[0][0][0], a[1], a[0][0][2]], a[0][2]])])

T1576(P, here, a):
    v1 = P[here + 1]([a[0][0][0], a[0][3], [a[1], a[0][0][3]]])
    return P[here + 5]([a[0][0][0], (a[0][0][0] - 1), 0, v1[1], v1[1]])

T1577(P, here, a):
    v1 = P[here + 1]([a[0][0][2][0], len(a[0][0][2][1]), a[0][2], a[0][3]])
    v2 = P[here + 175](
        [
            [a[0][0], v1, a[0][4]],
            a[0][1][1],
            P[here + 210]([(len(v1[2]) + 1), 0]),
            a[1],
            a[0][1][0]
        ]
    )
    v3 = P[here + 150](
        [
            [0],
            P[here + 137](
                [v1, P[here + 116]([a[0][0][2][0], 1, (a[0][0][2][0] - 1), a[0][5], a[0][4]])]
            )
        ]
    )
    v4 = P[here + 161]([v3, v2[0]])
    if (v4 < len(v2[0])):
        return [0, [1, v2[0][v4][1], v2[1]]]
    else:
        return [0, [0]]

T1578(P, here, a):
    return P[here + 54](
        [
            [0],
            P[here + 41](
                [
                    a[0][1],
                    P[here + 20](
                        [
                            a[0][1][0][0],
                            1,
                            (a[0][1][0][0] - 1),
                            P[here + 28](
                                [
                                    a[0][0],
                                    P[here + 29](a[1]),
                                    P[here + 20](
                                        [
                                            a[0][1][0][0],
                                            1,
                                            1,
                                            a[0][2],
                                            P[here + 7](
                                                [
                                                    [
                                                        a[0][1][0][0],
                                                        a[0][1][2],
                                                        a[0][1][0][2]
                                                    ],
                                                    P[here + 1](a[2])
                                                ]
                                            )
                                        ]
                                    )
                                ]
                            ),
                            a[0][2]
                        ]
                    )
                ]
            )
        ]
    )

T1579(P, here, a):
    v1 = P[here - 90124]([a[0], P[here + 1](a[1])])
    return P[here - 21]([[v1[0], v1[3], v1[1]], a[2]])

T1580(P, here, a):
    v1 = P[here - 64]([a[0][0][0], a[2], a[0][1][0]])
    if (P[here + 1]([v1, a[1]]) < len(a[1])):
        return a[1]
    else:
        return concat(a[1], [[v1, P[here + 5]([a[2], a[0][1][1]])]])

T1581(P, here, a):
    v1 = P[here - 22](a)
    return [v1, P[here + 1]([a, v1])]

T1582(P, here, a):
    v1 = P[here + 1](a)
    v2 = primitive(1, [v1, [a[0][4]]])
    return P[here + 2]([a[0][4], v2])

T1583(P, here, a):
    return P[here + 2]([(a[0][4] + len(a[1])), P[here + 9]([[a[0][0], a[1], a[0][4]], a[0][1]])])

T1584(P, here, a):
    return P[here + 27](P[here + 1]([a[0], P[here + 19]([P[here - 6](a[0]), a[1]])]))

T1585(P, here, a):
    return P[here + 5]([a[1], P[here + 1]([[a[0][0], a[0][1], a[0][2], a[1]], a[0][1]])])

T1586(P, here, a):
    return (a[0][2] + P[here - 32]([P[here - 97]([a[0][0], a[0][3], a[1][0]]), a[0][1]]))
~~~
