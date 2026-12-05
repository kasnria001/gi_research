# 子程序体 T817–T1167

给定当前表 P、地址 here 和输入 a，按以下指令执行。下标到子程序体的对应关系见[目录](../procedures.md)。

~~~text
T817(P, here, a):
    d, x = a[0], a[1]
    if x[0][2]:
        if len(x[0][1]):
            v3 = P[here + 179]([d, [x[0][0][1], x[0][0][2], x[0][1][0][0]]])
            v4 = P[here + 242]([d, x[0][1]])
            return [
                2,
                [
                    [
                        x[0][0],
                        v4,
                        0,
                        concat(x[0][3], [[x[0][6], x[0][8]]]),
                        x[0][4],
                        v3,
                        x[0][6],
                        0,
                        v3,
                        x[0][0][5],
                        [],
                        x[0][1][0],
                        [],
                        [],
                        concat(x[0][14], [[x[0][11], x[0][13], x[0][12]]])
                    ],
                    0
                ]
            ]
        else:
            return [
                0,
                [
                    concat(x[0][3], [[x[0][6], x[0][8]]]),
                    concat(x[0][14], [[x[0][11], x[0][13], x[0][12]]])
                ]
            ]
    else:
        return [
            2,
            [
                [
                    x[0][0],
                    x[0][1],
                    1,
                    x[0][3],
                    x[0][4],
                    x[0][5],
                    x[0][8],
                    0,
                    x[0][5],
                    x[0][0][5],
                    [],
                    x[0][11],
                    [],
                    x[0][12],
                    x[0][14]
                ],
                0
            ]
        ]

T818(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 145]([d, [x[0][0][1], x[0][8], x[0][11][1]]])
    v4 = [
        P[here + 257]([d, [x[0][0][7], P[here + 244]([d, [x[0][0][0][0], x[0][8]]])]]),
        P[here + 257]([d, [x[0][0][7], P[here + 244]([d, [x[0][0][0][0], v3]])]])
    ]
    v5 = P[here + 264]([d, [v4, x[0][4]]])
    v6 = P[here + 1]([d, [x[0], v4, v5]])
    v7 = P[here + 332]([d, [x[0][0][0][0], v3]])
    v8 = P[here + 8]([d, [x[0][0][0][0], x[1]]])
    v9 = P[here + 363](
        [d, [x[0][0][0][2], (if x[0][2] then x[0][0][0][4] else x[0][0][0][3]), v6[0][0]]]
    )
    v10 = P[here + 241]([d, v6[0]])
    return [
        1,
        1,
        [x[0][0][0][0], v7, v8, v9[0], v9[1], x[0][0][0][5], [], 0, 2, x[0][0][0][9]],
        [
            x[0][0],
            x[0][1],
            x[0][2],
            x[0][3],
            v6[1],
            x[0][5],
            x[0][6],
            x[0][7],
            x[0][8],
            x[0][9],
            [v10, [], v7, v8, x[1], v6[0][0]],
            x[0][11],
            x[0][12],
            x[0][13],
            x[0][14]
        ]
    ]

T819(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < len(x[0][4])):
        return [x[0][4][x[2]][2], x[0][4]]
    else:
        v3 = P[here + 272]([d, [x[0][0][1], x[0][8], x[0][11][1], x[0][0][4]]])
        v4 = P[here + 309]([d, [0, v3]])
        v5 = P[here + 312]([d, [x[0][0][6], v4]])
        v6 = P[here + 324]([d, [0, v5]])
        v7 = P[here + 328]([d, [[concat(x[1], [v6])], x[0][4]]])
        return [v6, v7]

T820(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 401]([d, [x[0][10][5], x[1]]])
    v4 = P[here + 327]([d, [x[0][10][1], v3]])
    if len(x[0][10][0]):
        return P[here + 4]([d, [x[0], v4]])
    else:
        return P[here + 5]([d, [x[0], v4]])

T821(P, here, a):
    d, x = a[0], a[1]
    return P[here + 354]([d, [x[1], x[0]]])

T822(P, here, a):
    d, x = a[0], a[1]
    return (P[here + 353]([d, [x[1], x[0]]]) = 0)

T823(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 357](
        [
            d,
            [x[0][0][0][2], (if x[0][2] then x[0][0][0][4] else x[0][0][0][3]), x[0][10][0][0]]
        ]
    )
    v4 = P[here + 235]([d, x[0][10][0]])
    return [
        1,
        1,
        [
            x[0][0][0][0],
            x[0][10][2],
            x[0][10][3],
            v3[0],
            v3[1],
            x[0][0][0][5],
            [],
            0,
            2,
            x[0][0][0][9]
        ],
        [
            x[0][0],
            x[0][1],
            x[0][2],
            x[0][3],
            x[0][4],
            x[0][5],
            x[0][6],
            x[0][7],
            x[0][8],
            x[0][9],
            [v4, x[1], x[0][10][2], x[0][10][3], x[0][10][4], x[0][10][0][0]],
            x[0][11],
            x[0][12],
            x[0][13],
            x[0][14]
        ]
    ]

T824(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 404]([d, [x[0][0][1], x[0][0][2], x[1]]])
    v4 = P[here + 459]([d, [x[0][10][4], x[0][9]]])
    return [
        2,
        [
            [
                x[0][0],
                x[0][1],
                x[0][2],
                x[0][3],
                x[0][4],
                x[0][5],
                x[0][6],
                (x[0][7] + 1),
                v3,
                v4,
                [],
                x[0][11],
                concat(x[0][12], [[x[0][8], x[0][10][4]]]),
                x[0][13],
                x[0][14]
            ],
            0
        ]
    ]

T825(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 344]([d, x[0]])
    return P[here + 347]([d, [x[1], v3]])

T826(P, here, a):
    d, x = a[0], a[1]
    if (P[here + 1]([d, [x[0], x[1], [], x[2], x[3]]]) = x[4]):
        v3 = P[here + 73]([d, [x, x[5]]])
        if len(v3):
            return v3
        else:
            if (P[here + 1]([d, [x[0], x[1], x[5], x[2], x[3]]]) = x[4]):
                return []
            else:
                v4 = P[here + 100]([d, [(x[0][0] + x[0][1]), P[here + 87]([d, [x[0][0], x[1]]])]])
                return P[here + 77]([d, [[x, v4], x[5]]])
    else:
        return []

T827(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0], x[1], x[2]]])
    return len(P[here + 34]([d, [x[0], v3, x[3], x[4]]]))

T828(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0][0], x[1]]])
    return P[here + 14]([d, [0, v3, x[2], x[3], (x[0][0] + x[0][1])]])

T829(P, here, a):
    d, x = a[0], a[1]
    return ((P[here - 71]([d, [x[0][0], x[0][1], [x[1]], x[0][2], x[0][3]]]) = x[0][4]) = 0)

T830(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 3]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T831(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 5]([d, [[x[0][1], x[1]], P[here + 8]([d, (x[0][0][0][0] + x[0][0][0][1])])]])
    return (P[here - 75]([d, [x[0][0][0], x[0][0][1], v3, x[0][0][2], x[0][0][3]]]) = 1)

T832(P, here, a):
    d, x = a[0], a[1]
    return (x[0][0][x[1]] = x[0][0][x[0][1]])

T833(P, here, a):
    d, x = a[0], a[1]
    if P[here + 1]([d, [x[1][0], x[0][0]]]):
        if P[here + 1]([d, [x[0][0], x[1][0]]]):
            if P[here + 1]([d, [x[1][1], x[0][1]]]):
                return P[here + 1]([d, [x[0][1], x[1][1]]])
            else:
                return 0
        else:
            return 0
    else:
        return 0

T834(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 309]([d, [x[0][0], x[0][1][x[1]]]])])

T835(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 353]([d, [x[0][0], x[0][1][x[1]]]])])

T836(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, len(x[0])])
    v4 = P[here + 4]([d, [x[1], x[2]]])
    v5 = P[here + 8]([d, [[x[0], x[1]], v3]])
    v6 = P[here + 8]([d, [[x[0], v4], v3]])
    v7 = P[here + 12]([d, [v5, v6]])
    return [P[here + 24]([d, [v7, v5]]), P[here + 24]([d, [v7, v6]])]

T837(P, here, a):
    d, x = a[0], a[1]
    return (x[0][0][x[1]] * (x[0][1][x[1]] + 1))

T838(P, here, a):
    d, x = a[0], a[1]
    if len(x[1]):
        return P[here + 5]([d, [P[here + 1]([d, [x[0], x[1][0]]]), x[1][1][1]]])
    else:
        return []

T839(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [0, x[1]]])
    v4 = P[here + 5]([d, [[x[0][1], x[0][0]], v3, x[2]]])
    return P[here + 1]([d, [0, v4]])

T840(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 463]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T841(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    if v3[0]:
        if v3[1]:
            v4 = P[here - 3300999]([d, v3[2]])
        else:
            v4 = P[here - 3301000]([d, v3[2]])
        return P[here]([d, [v3[3], v4]])
    else:
        return v3[1]

T842(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 99]([d, x])
    if (v3[0] = 2):
        return P[here]([d, v3[1]])
    else:
        return v3

T843(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1](
        [d, [x[0], x[1], P[here + 7]([d, x[0]]), (2 * P[here + 4]([d, [x[0], x[1]]]))]]
    )

T844(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, x[3], 0, []]])

T845(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 7]([d, [[x[1], []], x[0][0], x[0][1]]])
    if (len(P[here + 10]([d, [v3[1], x[0][2]]])) = x[0][1]):
        return concat(x[2], [v3])
    else:
        return x[2]

T846(P, here, a):
    d, x = a[0], a[1]
    if (x[0][5] = 0):
        return P[here + 1]([d, x])
    else:
        if (x[0][5] = 1):
            return P[here + 2]([d, x])
        else:
            return P[here + 3]([d, x])

T847(P, here, a):
    d, x = a[0], a[1]
    if (len(x[0][4]) < (x[0][0][8] * x[0][0][8])):
        return P[here + 4]([d, x])
    else:
        return [
            0,
            [
                x[0][0][0],
                x[0][0][1],
                x[0][0][2],
                x[0][0][3],
                x[0][0][4],
                [x[0][0][6], x[0][4]]
            ]
        ]

T848(P, here, a):
    d, x = a[0], a[1]
    if (x[0][1] = x[0][0][7]):
        return [2, [[x[0][0], x[0][1], x[0][2], x[0][3], concat(x[0][4], [len(x[0][2])]), 0], []]]
    else:
        if len(x[0][2]):
            return P[here + 2]([d, x])
        else:
            return [2, [[x[0][0], (x[0][1] + 1), x[0][2], x[0][3], x[0][4], x[0][5]], []]]

T849(P, here, a):
    d, x = a[0], a[1]
    if len(x[1]):
        v3 = P[here + 13]([d, [x[0][2][0], x[1][0]]])
        v4 = P[here + 17]([d, [[x[1][1], v3], x[0][3]]])
        if (v4 < len(x[0][3])):
            return [2, [[x[0][0], (x[0][1] + 1), [x[0][3][v4][1]], x[0][3], x[0][4], 1], []]]
        else:
            return [
                2,
                [
                    [
                        x[0][0],
                        (x[0][1] + 1),
                        [v3],
                        concat(x[0][3], [[x[1][1], v3]]),
                        x[0][4],
                        1
                    ],
                    []
                ]
            ]
    else:
        return [2, [[x[0][0], (x[0][1] + 1), [], x[0][3], x[0][4], 1], []]]

T850(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][0][6][(len(x[0][4]) div x[0][0][8])]
    v4 = P[here + 8]([d, [x[0][0][1][1], v3[1], x[0][0][5]]])
    v5 = v4[(1 + v3[0])][x[0][1]]
    v6 = P[here + 9]([d, [x[0][0][1], v5, v4[0]]])
    v7 = P[here + 7]([d, [x[0][0][1][0], v5[1]]])
    v8 = P[here + 516](
        [
            d,
            [
                x[0][0][0][2],
                x[0][0][0][(3 + v3[0])],
                x[0][0][0][(3 + x[0][0][6][(len(x[0][4]) mod x[0][0][8])][0])],
                x[0][2][0]
            ]
        ]
    )
    return [
        1,
        1,
        [x[0][0][1][0], v6, v7, v8[0], v8[1], x[0][0][0][5], [], 0, 2, x[0][0][0][9]],
        [x[0][0], x[0][1], x[0][2], x[0][3], x[0][4], 2]
    ]

T851(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 95]([d, [x[0][0][1][0], x[0][0][6][(len(x[0][4]) div x[0][0][8])][1]]])
    v4 = P[here + 95]([d, [x[0][0][1][0], x[0][0][6][(len(x[0][4]) mod x[0][0][8])][1]]])
    v5 = P[here + 195]([d, [x[0][0][1], x[0][0][2], v3, x[0][0][8]]])
    v6 = P[here + 101]([d, [v4, v5]])
    if (v6 < len(v5)):
        v7 = P[here + 115]([d, [x[0][0][1], x[0][0][2], v3]])
        v8 = P[here + 235]([d, [x[0][0][1][0], v7]])
        v9 = P[here + 107]([d, [v5[v6][1], P[here + 104]([d, x[0][0][1][0]])]])
        return P[here + 3]([d, [x[0], [v8, v9]]])
    else:
        return [2, [[x[0][0], 0, [], x[0][3], x[0][4], 1], []]]

T852(P, here, a):
    d, x = a[0], a[1]
    return P[here + 96]([d, [x[0], x[1][0]]])

T853(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 12]([d, [x[1], x[0][3]]])
    if (v3 < len(x[0][3])):
        return [2, [[x[0][0], 0, [x[0][3][v3][1]], x[0][3], x[0][4], 1], []]]
    else:
        return [2, [[x[0][0], 0, [x[1][1]], concat(x[0][3], [x[1]]), x[0][4], 1], []]]

T854(P, here, a):
    d, x = a[0], a[1]
    return P[here + 94]([d, [x[0], x[1][0][0]]])

T855(P, here, a):
    d, x = a[0], a[1]
    return P[here + 500]([d, [x[1], x[0]]])

T856(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 98]([d, x[0]])
    return P[here + 492]([d, [x[1], v3]])

T857(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 1]([d, [x[0], x[1]]])
    v4 = P[here + 488]([d, [v3, x[2]]])
    return x[2][v4]

T858(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 107]([d, [x[0], x[1][0], x[2][1]]])
    return P[here + 227]([d, [x[0][0], v3]])

T859(P, here, a):
    d, x = a[0], a[1]
    if P[here + 1]([d, [x[1][0], x[0][0]]]):
        if P[here + 1]([d, [x[0][0], x[1][0]]]):
            return primitive(1, [x[1][0], P[here + 18]([d, [P[here + 6]([d, x[1][1]]), x[0][1]]])])
        else:
            return 0
    else:
        return 0

T860(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 96]([d, [x[0][0], x[0][1][x[1]]]])])

T861(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 101]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T862(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 493]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T863(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 495]([d, [x[0][0], x[0][1][x[1]]]])])

T864(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, len(x[0])])
    v4 = P[here + 4]([d, [x[2], x[3]]])
    v5 = P[here + 8]([d, [[x[0], x[1]], v3]])
    v6 = P[here + 8]([d, [[x[0], v4], v3]])
    v7 = P[here + 12]([d, [v5, v6]])
    return [P[here + 29]([d, [v7, v5]]), P[here + 29]([d, [v7, v6]])]

T865(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 5]([d, x])
    return [x, v3, v4, P[here + 12]([d, [x, v3, v4]])]

T866(P, here, a):
    d, x = a[0], a[1]
    v3 = x[1][1]
    v4 = P[here + 82]([d, [x[5], P[here + 1]([d, [v3, 64]])]])
    return P[here + 3]([d, [v3, v4]])

T867(P, here, a):
    d, x = a[0], a[1]
    return P[here + 75]([d, [x, P[here + 72]([d, P[here + 69]([d, x])])]])

T868(P, here, a):
    d, x = a[0], a[1]
    return P[here + 77]([d, [[x[1], []], x[0][0], x[0][1]]])[1]

T869(P, here, a):
    d, x = a[0], a[1]
    return primitive(19, [P[here + 108]([d, [x[0], 0]]), x[1][0], x[1][1]])

T870(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, P[here + 5]([d, [x[1][1], x[3]]])])

T871(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 109]([d, x])
    v4 = P[here + 68]([d, x[0]])
    v5 = P[here + 141]([d, [[x[0], v3], v4]])
    v6 = len(P[here + 144]([d, [[x[0], v3], v4]]))
    if len(v5):
        return P[here + 3]([d, [x, v5]])
    else:
        if ((2 * v6) < x[0]):
            return 3
        else:
            return 0

T872(P, here, a):
    d, x = a[0], a[1]
    return (x[0][0] < (2 * P[here + 146]([d, [x[0][1][x[1]], x[0][1]]])))

T873(P, here, a):
    d, x = a[0], a[1]
    return (1 - (1 = P[here + 145]([d, [x[0][1][x[1]], x[0][1]]])))

T874(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 149]([d, x])
    if ((2 * primitive(5, x[0])) < (P[here + 157]([d, len(x[1])]) * primitive(5, v3))):
        return 2
    else:
        return 1

T875(P, here, a):
    d, x = a[0], a[1]
    return [x[0], P[here + 162]([d, [[P[here + 64]([d, x[0]])], P[here + 159]([d, [x[0], x[1]]])]])]

T876(P, here, a):
    d, x = a[0], a[1]
    if (x[2] = 2):
        return P[here + 2]([d, P[here + 1]([d, P[here - 2]([d, [x[0][1][1], x[0][3]]])])])
    else:
        if (x[2] = 3):
            return P[here + 3]([d, [x[1][0], x[0][1][1], 64]])
        else:
            return P[here + 100]([d, [65, 0]])

T877(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 102]([d, x])
    v4 = P[here + 61]([d, x[0]])
    return P[here + 134]([d, [[x[0], v3], v4]])

T878(P, here, a):
    d, x = a[0], a[1]
    return P[here + 158](
        [
            d,
            [[x[0], x[1], x[2], x[3], x[4], x[5], x[6], x[7]], P[here + 98]([d, [57, x[0]]])]
        ]
    )

T879(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 56]([d, [x[1], (x[2] + 1)]])
    v4 = P[here + 160]([d, [x, P[here + 59]([d, v3])]])
    return P[here + 65]([d, [[v4, []], x[1], (x[2] + 1)]])[1]

T880(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1](
        [
            d,
            [
                x[0][0],
                P[here + 64]([d, [[x[1], []], x[0][1], (x[0][2] + 1)]])[1],
                x[0][1],
                x[0][2]
            ]
        ]
    )

T881(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 170]([d, [x, P[here + 57]([d, x[3]])]])
    if (v3 < x[3]):
        v4 = P[here + 6]([d, [x, v3]])
        if P[here + 167]([d, [[v4, x[2]], P[here + 57]([d, x[2]])]]):
            return P[here + 10](
                [d, [[v4, x[2]], P[here + 8]([d, [x, v3, x[1][x[3]], x[1][x[3]]]])]]
            )
        else:
            return 1
    else:
        return 0

T882(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, P[here + 5]([d, x])]])

T883(P, here, a):
    d, x = a[0], a[1]
    if (x[0][1] < x[0][0][3]):
        if P[here + 165]([d, [[x[1], x[0][0][2]], P[here + 55]([d, x[0][0][2]])]]):
            if ((x[0][1] + 1) < x[0][0][3]):
                return P[here + 1]([d, x])
            else:
                return 0
        else:
            return 1
    else:
        return 0

T884(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 170]([d, [[x[1], x[0][0][2]], P[here + 54]([d, x[0][0][2]])]])
    v4 = P[here + 173](
        [
            d,
            [
                [x[0][0], x[0][1], x[1], x[1][v3], 0],
                P[here + 54]([d, (x[0][0][2] * x[0][0][2])])
            ]
        ]
    )
    if (v4 < (x[0][0][2] * x[0][0][2])):
        return P[here + 176](
            [
                d,
                [
                    [
                        x[0][0],
                        x[0][1],
                        x[1],
                        x[1][v3],
                        P[here + 5](
                            [d, [x[0][0], x[0][1], (v4 div x[0][0][2]), (v4 mod x[0][0][2])]]
                        )
                    ],
                    P[here + 54]([d, (x[0][0][2] * x[0][0][2])])
                ]
            ]
        )
    else:
        return 0

T885(P, here, a):
    d, x = a[0], a[1]
    if ((x[1] div x[0][0][2]) = (x[1] mod x[0][0][2])):
        return 0
    else:
        if (x[0][2][(x[1] div x[0][0][2])] = x[0][3]):
            return (x[0][2][(x[1] mod x[0][0][2])] = x[0][3])
        else:
            return 0

T886(P, here, a):
    d, x = a[0], a[1]
    if P[here - 1]([d, x]):
        return sub(
            1,
            eq(
                P[here + 3](
                    [d, [x[0][0], x[0][1], (x[1] div x[0][0][2]), (x[1] mod x[0][0][2])]]
                ),
                x[0][4]
            )
        )
    else:
        return 0

T887(P, here, a):
    d, x = a[0], a[1]
    return P[here + 158]([d, [x, P[here + 51]([d, x[0][2]])]])

T888(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0][0], x[0][1], x[1], x[1]]])

T889(P, here, a):
    d, x = a[0], a[1]
    return x[0][0][P[here + 153]([d, x])]

T890(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0], x[0][0][x[1]]]])

T891(P, here, a):
    d, x = a[0], a[1]
    return ((3 * x[0][1]) < ((4 * P[here + 126]([d, [x[1], x[0][0]]])) + 1))

T892(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 26]([d, [x[0][1][1], 65]])
    v4 = P[here + 1]([d, [x[2], x]])
    return P[here + 3]([d, [[0, x, v3, 0, [[], []], v4], 0]])

T893(P, here, a):
    d, x = a[0], a[1]
    if x[0]:
        if (x[0] = 1):
            return P[here + 9971]([d, x[1]])
        else:
            return P[here + 99971]([d, x[1]])
    else:
        return P[here + 9]([d, x[1]])

T894(P, here, a):
    d, x = a[0], a[1]
    if x[0]:
        if (x[0] = 1):
            return P[here + 29]([d, x[1]])
        else:
            return P[here + 99971]([d, x[1]])
    else:
        return P[here + 9]([d, x[1]])

T895(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    if v3[0]:
        if v3[1]:
            v4 = P[here - 3601030]([d, v3[2]])
        else:
            v4 = P[here - 3601031]([d, v3[2]])
        return P[here]([d, [v3[3], v4]])
    else:
        return v3[1]

T896(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    if (v3[0] = 2):
        return P[here]([d, v3[1]])
    else:
        return v3

T897(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0]
    v4 = v3[0]
    if v4:
        if (v4 = 1):
            return P[here + 2]([d, v3])
        else:
            return P[here + 3]([d, x])
    else:
        return P[here + 1]([d, v3])

T898(P, here, a):
    d, x = a[0], a[1]
    if (x[3] < len(x[2])):
        return [2, [[1, x[1], x[2], (x[3] + 1), x[4], [x[1], x[2][x[3]], x[5]]], 0]]
    else:
        return [0, x[4]]

T899(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 5]([d, [x[1][2], x[5]]])
    if v3[0]:
        return [1, v3[1], v3[2], [3, x[1], x[2], x[3], x[4], v3[3]]]
    else:
        return [2, [[0, x[1], x[2], x[3], P[here + 2]([d, [x[4], v3[1]]]), v3[1][2]], 0]]

T900(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0]
    return [2, [[1, v3[1], v3[2], v3[3], v3[4], [v3[5], x[1]]], 0]]

T901(P, here, a):
    d, x = a[0], a[1]
    return [P[here + 135]([d, [x[0][0], x[1][0]]]), P[here + 135]([d, [x[0][1], x[1][1]]])]

T902(P, here, a):
    d, x = a[0], a[1]
    return 0

T903(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][0]
    v4 = v3[1][1]
    v5 = P[here - 29]([d, [v4, v3[3]]])
    v6 = P[here - 29]([d, [v4, v3[4]]])
    v7 = P[here + 76]([d, v5])
    v8 = P[here + 76]([d, v6])
    v9 = P[here + 1]([d, [v7, v8]])
    return [0, [[], v9, x[2]]]

T904(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[0]])
    v4 = P[here + 1]([d, x[1]])
    v5 = P[here + 5]([d, [v3[1], v4[1]]])
    if v5:
        v6 = P[here + 183]([d, [x[0], v3[4]]])
        v7 = P[here + 186]([d, [[x[0][v6], v6], v3[4]]])
        v8 = P[here + 9]([d, v3])
        v9 = P[here + 13]([d, [v7, v8]])
        v10 = P[here + 201]([d, [v4[3], v3[2]]])
        v11 = P[here + 15]([d, v10])
        if v11:
            v12 = P[here + 201]([d, [v10, v7]])
        else:
            v12 = v10
        return [[v12, v9]]
    else:
        return []

T905(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 33]([d, len(x)])
    v4 = P[here + 158]([d, [x, v3]])
    v5 = P[here + 161]([d, [[x, v4, v3], v3]])
    v6 = P[here + 167]([d, v5])
    return [x, v4, v5, v6, v3]

T906(P, here, a):
    d, x = a[0], a[1]
    return P[here + 111]([d, [x[0][x[1]], x[0]]])

T907(P, here, a):
    d, x = a[0], a[1]
    return len(P[here + 162]([d, [[x[0][0], x[0][1], x[1]], x[0][2]]]))

T908(P, here, a):
    d, x = a[0], a[1]
    return add(
        (x[0][1][x[1]] < x[0][1][x[0][2]]),
        mul(
            (x[0][1][x[1]] = x[0][1][x[0][2]]),
            add(
                (x[0][0][x[1]] < x[0][0][x[0][2]]),
                ((x[0][0][x[1]] = x[0][0][x[0][2]]) * (x[1] < x[0][2]))
            )
        )
    )

T909(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 29]([d, (len(x[0]) + 1)])
    return P[here + 175]([d, [x, v3]])

T910(P, here, a):
    d, x = a[0], a[1]
    return (P[here + 107]([d, [x[1], x[0][0]]]) = P[here + 107]([d, [x[1], x[0][1]]]))

T911(P, here, a):
    d, x = a[0], a[1]
    return (1 - (x[0][x[1]] = x[1]))

T912(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 180]([d, [[x[0], x[4]], x[4]]])
    v4 = P[here + 25]([d, (len(x[4]) * len(x[4]))])
    v5 = P[here + 183]([d, [x, v4]])
    return P[here + 123]([d, [v3, v5]])

T913(P, here, a):
    d, x = a[0], a[1]
    return P[here + 176]([d, [[x[0][0][x[1]], x[1]], x[0][1]]])

T914(P, here, a):
    d, x = a[0], a[1]
    if (x[0][1][(x[1] div len(x[0][4]))] = x[0][1][(x[1] mod len(x[0][4]))]):
        return P[here + 184](
            [
                d,
                [
                    [
                        x[0][0],
                        x[0][2],
                        x[0][3],
                        x[0][0][(x[1] div len(x[0][4]))],
                        x[0][0][(x[1] mod len(x[0][4]))]
                    ],
                    x[0][4]
                ]
            ]
        )
    else:
        return x[0][4]

T915(P, here, a):
    d, x = a[0], a[1]
    if (x[0][0][x[1]] = x[0][0][x[0][3]]):
        return x[0][2][((x[0][1][x[1]] - x[0][1][x[0][3]]) + x[0][1][x[0][4]])]
    else:
        if (x[0][0][x[1]] = x[0][0][x[0][4]]):
            return x[0][2][((x[0][1][x[1]] - x[0][1][x[0][4]]) + x[0][1][x[0][3]])]
        else:
            return x[1]

T916(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 21]([d, (2 * len(x[1]))])
    return P[here + 185]([d, [x, v3]])

T917(P, here, a):
    d, x = a[0], a[1]
    if P[here + 1]([d, x[0][1][(x[1] div 2)]]):
        if (x[1] mod 2):
            return P[here + 187]([d, [x[0][0], x[0][1][(x[1] div 2)]]])
        else:
            return P[here + 187]([d, [x[0][1][(x[1] div 2)], x[0][0]]])
    else:
        if (x[1] mod 2):
            return P[here + 187](
                [d, [P[here + 187]([d, [x[0][0], x[0][1][(x[1] div 2)]]]), x[0][0]]]
            )
        else:
            return x[0][1][(x[1] div 2)]

T918(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 19]([d, len(x)])
    v4 = P[here + 190]([d, [[x, v3], v3]])
    return P[here + 196]([d, [0, v4, 0]])

T919(P, here, a):
    d, x = a[0], a[1]
    return len(P[here + 192]([d, [[x[0][0], x[1]], x[0][1]]]))

T920(P, here, a):
    d, x = a[0], a[1]
    if (len(x) = 3):
        if x[2][0]:
            return [1, 1, x[2][1], [1, x[2]]]
        else:
            return [0, [[], [], x[2]]]
    else:
        v3 = x[0][0]
        v4 = x[0][1]
        if (v3 = 1):
            return [1, 1, v4[2], [2, v4, x[1]]]
        else:
            if (v3 = 2):
                return [1, 1, v4[3], [3, v4, x[0][2], x[1]]]
            else:
                return [
                    0,
                    [
                        [
                            P[here + 1]([d, [v4[4], x[0][2], x[0][3], v4[6]]]),
                            P[here + 1]([d, [v4[5], x[0][2], x[1], v4[6]]])
                        ],
                        [],
                        v4
                    ]
                ]

T921(P, here, a):
    d, x = a[0], a[1]
    if len(x[2]):
        return [
            P[here + 181]([d, [x[0], x[2][0]]]),
            [x[1][1][1][0], [x[1][1][0], P[here + 112]([d, [x[1][1][1], x[3]]])]]
        ]
    else:
        return [x[1][1][1][0], []]

T922(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 193]([d, [[x[0], x[1]], P[here + 13]([d, len(x[0])])]])
    v4 = P[here + 196]([d, [[x[0], v3], v3]])
    v5 = P[here + 203]([d, [x[2], v3]])
    v6 = len(v3)
    v7 = P[here + 207]([d, [[v4, v5, v6], P[here + 13]([d, ((v6 * v6) * v6)])]])
    if (v7 < ((v6 * v6) * v6)):
        return [
            v4[v5][(v7 div (v6 * v6))],
            v4[v5][((v7 div v6) mod v6)],
            v4[(v7 mod v6)][((v7 div v6) mod v6)],
            v3[(v7 div (v6 * v6))],
            v3[((v7 div v6) mod v6)]
        ]
    else:
        return []

T923(P, here, a):
    d, x = a[0], a[1]
    return (x[0][0][x[1]][x[1]] = x[0][1])

T924(P, here, a):
    d, x = a[0], a[1]
    return P[here + 197]([d, [x[0][0][x[1]], x[0][1]]])

T925(P, here, a):
    d, x = a[0], a[1]
    v3 = (x[1] div (x[0][2] * x[0][2]))
    v4 = ((x[1] div x[0][2]) mod x[0][2])
    v5 = (x[1] mod x[0][2])
    v6 = x[0][0][x[0][1]]
    v7 = v6[v3]
    v8 = v6[v4]
    v9 = x[0][0][v5][v4]
    v10 = P[here + 207]([d, [[v6, v7], P[here + 10]([d, x[0][2]])]])
    v11 = P[here + 207]([d, [[v6, v8], P[here + 10]([d, x[0][2]])]])
    v12 = P[here + 210]([d, [[x[0][0], v9, v11], v10]])
    return P[here + 3]([d, [x[0][2], v7, v8, v6[x[0][1]], v6[v5], v10, v11, v12]])

T926(P, here, a):
    d, x = a[0], a[1]
    return (x[0][0][x[1]] = x[0][1])

T927(P, here, a):
    d, x = a[0], a[1]
    return P[here + 211]([d, [[x[0][0][x[1]], x[0][1]], x[0][2]]])

T928(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 213]([d, [1, x[7]]])
    v4 = P[here + 216]([d, [x[7], P[here + 7]([d, len(x[6])])]])
    v5 = P[here + 222]([d, [x[7], x[7]]])
    return mul(
        mul(
            mul(
                mul(
                    mul(
                        mul(
                            mul(
                                mul(
                                    mul(
                                        mul(
                                            ((3 * x[0]) < (4 * len(x[5]))),
                                            ((x[2] = x[1]) < 1)
                                        ),
                                        ((x[1] = x[3]) < 1)
                                    ),
                                    ((x[2] = x[3]) < 1)
                                ),
                                (P[here + 86]([d, [v3[0], v3]]) = len(x[5]))
                            ),
                            (P[here + 86]([d, [v4[0], v4]]) = len(x[6]))
                        ),
                        (x[4] = x[1])
                    ),
                    (v4[0] < len(x[5]))
                ),
                v5
            ),
            ((len(x[5]) + len(x[6])) < (x[0] + 1))
        ),
        ((16 * (len(x[5]) * len(x[6]))) < ((3 * (x[0] * x[0])) + 1))
    )

T929(P, here, a):
    d, x = a[0], a[1]
    return P[here + 85]([d, [1, P[here + 218]([d, [x[1], x[0]]])]])

T930(P, here, a):
    d, x = a[0], a[1]
    return ((2 * len(P[here + 222]([d, [x[1], x[0]]]))) < (len(x[0]) + 1))

T931(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 76]([d, [x[0][0], x[0][1][x[1]]]])])

T932(P, here, a):
    d, x = a[0], a[1]
    return [P[here + 1]([d, [[x[0], x[1], 0], x[1]]]), P[here + 1]([d, [[x[0], x[1], 1], x[1]]])]

T933(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [[x[0][0], x[0][2], x[1]], x[0][1]]])

T934(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 3]([d, x[0][2]])
    v4 = P[here + 3]([d, x[1]])
    v5 = P[here + 12]([d, len(x[1])])
    v6 = P[here + 15]([d, [v3, v5]])
    v7 = P[here + 15]([d, [v4, v5]])
    if v7:
        if v6:
            return P[here + 1]([d, [x[0][0], x[0][1], x[0][2], x[1]]])
        else:
            return 0
    else:
        if v6:
            return 0
        else:
            return P[here + 15]([d, [v3, v4]])

T935(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 17]([d, [[0, x[3]], x[0][0]]])
    v4 = P[here + 17]([d, [[x[1], x[2]], x[0][0]]])
    return x[0][1][((v3 * len(x[0][0])) + v4)]

T936(P, here, a):
    d, x = a[0], a[1]
    if (x[0][0] = x[1][0]):
        return P[here + 13]([d, [x[0][1], x[1][1]]])
    else:
        return 0

T937(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 18]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T938(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 142]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T939(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 144]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T940(P, here, a):
    d, x = a[0], a[1]
    v3 = primitive(0, x)
    return P[here + 1]([d, [x[0][0], v3]])

T941(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 160]([d, [x[0][0], x[0][1][x[1]]]])])

T942(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 161]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T943(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, x[0][3], 0, 0]])

T944(P, here, a):
    d, x = a[0], a[1]
    return add(
        (x[2] * x[0][0][2]),
        if_value(
            (((x[0][0][3] - 1) - x[1]) < x[0][1]),
            x[0][0][1][((x[0][0][3] - 1) - x[1])],
            (if (((x[0][0][3] - 1) - x[1]) = x[0][1]) then x[0][2] else x[0][3])
        )
    )

T945(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 159]([d, [x[0][0], x[0][1][x[1]]]])])

T946(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        return 1
    else:
        if P[here - 160]([d, [x[0][0], x[0][1][x[1]]]]):
            return 1
        else:
            return 0

T947(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 171]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T948(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 166]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T949(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 174]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T950(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        return 1
    else:
        if P[here - 176]([d, [x[0][0], x[0][1][x[1]]]]):
            return 1
        else:
            return 0

T951(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 161]([d, [x[0][0], x[0][1][x[1]]]])])

T952(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 163]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T953(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        if P[here - 176]([d, [x[0][0], x[0][1][x[1]]]]):
            return 1
        else:
            return 0
    else:
        return 0

T954(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 178]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T955(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 180]([d, [x[0][0], x[0][1][x[1]]]])])

T956(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 181]([d, [x[0][0], x[0][1][x[1]]]])])

T957(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 183]([d, [x[0][0], x[0][1][x[1]]]])])

T958(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 185]([d, [x[0][0], x[0][1][x[1]]]])])

T959(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 186]([d, [x[0][0], x[0][1][x[1]]]])])

T960(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 191]([d, [x[0][0], x[0][1][x[1]]]])])

T961(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 193]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T962(P, here, a):
    d, x = a[0], a[1]
    return P[here - 195]([d, [x[0][0], x[2], x[0][1][x[1]]]])

T963(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 194]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T964(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 196]([d, [x[0][0], x[0][1][x[1]]]])])

T965(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 206]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T966(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 208]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T967(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 210]([d, [x[0][0], x[0][1][x[1]]]])])

T968(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 214]([d, [x[0][0], x[0][1][x[1]]]])])

T969(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 129]([d, [x[0][0], x[0][1][x[1]]]])])

T970(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 217]([d, [x[0][0], x[0][1][x[1]]]])])

T971(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 219]([d, [x[0][0], x[0][1][x[1]]]])])

T972(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        if P[here - 221]([d, [x[0][0], x[0][1][x[1]]]]):
            return 1
        else:
            return 0
    else:
        return 0

T973(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    if v3[3]:
        return P[here + 2]([d, [v3[0], v3[1], v3[2]]])
    else:
        return [0]

T974(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0]
    v4 = v3[1][1]
    v5 = P[here + 8]([d, [v4, v3[3]]])
    v6 = P[here + 8]([d, [v4, v3[4]]])
    v7 = P[here + 13]([d, v5])
    v8 = P[here + 13]([d, v6])
    return [v3, v7, v8, ((len(v7) = len(v8)) * (1 < len(v7)))]

T975(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 81]([d, [v3[1], v3[0][0], v3[0][1], v3[2]]])
    v5 = P[here + 101]([d, [x[0][1], x[0][2], x[1]]])
    return P[here + 2]([d, [x[0][0], v4, v5, v3[3]]])

T976(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1]
    v4 = v3[1]
    v5 = P[here + 48]([d, [v4, x[1]]])
    v6 = P[here + 48]([d, [v4, x[2]]])
    v7 = P[here + 53]([d, [v5, v6, x[1]]])
    v8 = P[here + 54]([d, [v3, x[0][2]]])
    v9 = P[here + 158]([d, [v5, x[0][3]]])
    v10 = P[here + 174]([d, [0, v9]])
    return [v7, v8, (1 < (v4 - len(x[1]))), v10]

T977(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0][4], x[1][0]]])
    v4 = P[here + 1]([d, [x[0][4], x[1][1]]])
    return [
        1,
        [x[0][0], x[2], x[0][2], x[0][3], x[0][3], x[0][5], [], 0, 2, x[0][9]],
        [x[0][0], x[2], x[0][2], x[0][3], v3, x[0][5], [], 0, 2, x[0][9]],
        [x[0][0], x[2], x[0][2], x[0][3], v4, x[0][5], [], 0, 2, x[0][9]],
        x[1][0],
        x[1][1],
        x[3]
    ]

T978(P, here, a):
    d, x = a[0], a[1]
    return [
        x[0],
        P[here - 9837]([d, [[P[here - 9935]([d, x[0]])], P[here + 1]([d, [x[0], x[1]]])]])
    ]

T979(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here - 9940]([d, x[0]])
    return P[here + 33]([d, [[x[0], v3], v4]])

T980(P, here, a):
    d, x = a[0], a[1]
    return (x[0][0] < (2 * P[here - 9897]([d, [x[0][1][x[1]], x[0][1]]])))

T981(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[1], P[here - 9977]([d, x[0]])]])

T982(P, here, a):
    d, x = a[0], a[1]
    return P[here - 9902]([d, [x[1], x[0]]])

T983(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 10015]([d, x[0]])
    v4 = P[here - 10015]([d, x[1]])
    v5 = P[here - 9815]([d, [v4[3], v3[2]]])
    v6 = P[here - 10001]([d, v5])
    v7 = P[here - 9830]([d, [[x[2][0], x[2][1]], v3[4]]])
    v8 = P[here - 9830]([d, [[v3[3][0], v3[3][1]], v3[4]]])
    return [(if v6 then P[here - 9815]([d, [v5, v7]]) else v5), P[here - 9815]([d, [v7, v8]])]

T984(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 9983]([d, x[0][0]])
    v4 = P[here - 9983]([d, x[0][1]])
    v5 = P[here + 22]([d, [v4, x[1]]])
    return [x[0][0], P[here + 1]([d, x]), P[here + 1]([d, [x[0], v5]]), [x[0][0], [v3, v4]]]

T985(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0], x[1]]])
    v4 = P[here + 1]([d, [x[0], x[2]]])
    if x[3]:
        v5 = v4
    else:
        v5 = P[here - 10009]([d, x[0][0]])
    return [v3, P[here - 9842]([d, [v3, v5]])]

T986(P, here, a):
    d, x = a[0], a[1]
    v3 = primitive(3, [x[0][1], x[0][2], P[here + 2]([d, [x[0][3][1][0], x[1], x[0][0]]])])
    return P[here + 10]([d, [x[0][3], v3[0]]])[0]

T987(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0][0], x[2]]])
    v4 = P[here + 5]([d, [x[0], x[1], v3]])
    return P[here + 38]([d, [x[0][0], v4]])

T988(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    if (v3 = len(x[1])):
        return x[1]
    else:
        return P[here + 10]([d, [x[1][v3], x[1], x[0]]])

T989(P, here, a):
    d, x = a[0], a[1]
    return P[here - 10110]([d, P[here + 1]([d, [x[1][1], x[0]]])])

T990(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 10092]([d, len(x[0])])
    return P[here + 1]([d, [x, v3]])

T991(P, here, a):
    d, x = a[0], a[1]
    if x[0][1][x[1]]:
        return x[0][0][x[1]]
    else:
        return x[1]

T992(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 10097]([d, ((2 * len(x[1])) + 1)])
    return P[here + 1]([d, [x, v3]])

T993(P, here, a):
    d, x = a[0], a[1]
    if x[1]:
        if P[here - 10]([d, [x[0][2], x[0][1][((x[1] - 1) div 2)]]]):
            if ((x[1] - 1) mod 2):
                return P[here + 1]([d, [x[0][0], x[0][1][((x[1] - 1) div 2)]]])
            else:
                return P[here + 1]([d, [x[0][1][((x[1] - 1) div 2)], x[0][0]]])
        else:
            if ((x[1] - 1) mod 2):
                return P[here + 1](
                    [d, [P[here + 1]([d, [x[0][0], x[0][1][((x[1] - 1) div 2)]]]), x[0][0]]]
                )
            else:
                return x[0][1][((x[1] - 1) div 2)]
    else:
        return P[here + 1]([d, [x[0][0], x[0][0]]])

T994(P, here, a):
    d, x = a[0], a[1]
    return [P[here - 9935]([d, [x[0][0], x[1][0]]]), P[here - 9935]([d, [x[0][1], x[1][1]]])]

T995(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 99990]([d, [x[0][1][1], x[0][3]]])
    v4 = P[here - 99990]([d, [x[0][1][1], x[0][4]]])
    v5 = P[here + 1000]([d, [x[0][1][1], v3, x[3]]])
    v6 = P[here + 100000]([d, x])
    return [[v3, v4, v5, []], v6]

T996(P, here, a):
    d, x = a[0], a[1]
    if (len(x) = 3):
        return P[here + 1]([d, x])
    else:
        return P[here + 2]([d, x])

T997(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, [x[0], x[1], x[2][0]]])
    v4 = P[here + 14]([d, [x[0], x[1], v3[0], v3[1], x[2][1]]])
    return P[here + 3]([d, [v3[2], v4]])

T998(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 99999]([d, [x[0][1], x[1]]])
    return P[here + 2]([d, [x[0][0], v3]])

T999(P, here, a):
    d, x = a[0], a[1]
    if (x[0][2] = 2):
        return P[here + 2]([d, x])
    else:
        return P[here + 3]([d, x])

T1000(P, here, a):
    d, x = a[0], a[1]
    if x[1][0]:
        return [1, x[1][1], x[1][2], [x[0], x[1][3]]]
    else:
        return [0, [x[1][1][0], x[1][1][1], [x[0], x[1][1][2]]]]

T1001(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][0][1][1]
    v4 = P[here + 994]([d, [v3, x[2][1], x[1]]])
    v5 = P[here + 3]([d, [v4, x[2][3]]])
    if (v5 < len(x[2][3])):
        v6 = [x[2][3][v5][1], x[2][3]]
    else:
        v6 = P[here + 2]([d, [v3, [x[2][2], v4]]])
        v6 = [v6, concat(x[2][3], [[v4, v6]])]
    v7 = P[here + 995]([d, [v3, x[2][0], x[0][3], v6[0][0]]])
    v8 = P[here + 995]([d, [v3, x[2][1], x[1], v6[0][1]]])
    return [v7, v8, [x[2][0], x[2][1], x[2][2], v6[1]]]

T1002(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][0][1][1]
    v4 = P[here + 995]([d, [v3, 64, x[0][1][0], x[0][3]]])
    v5 = P[here + 995]([d, [v3, 64, x[0][1][1], x[1]]])
    return [v4, v5, x[2]]

T1003(P, here, a):
    d, x = a[0], a[1]
    return primitive(20, [P[here - 99896]([d, [x[0], 0]]), x[1][0], x[1][1]])

T1004(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0], x[1][0]]])

T1005(P, here, a):
    d, x = a[0], a[1]
    if (x[2][0] = 2):
        if (x[3][0] = 2):
            return P[here + 99985]([d, x])
        else:
            return [0, [[], [], x[4]]]
    else:
        if (x[2][0] = 1):
            if (x[3][0] = 1):
                return [0, [[], P[here + 1]([d, [x[2][2], x[3][2]]]), x[4]]]
            else:
                return [0, [[], [], x[4]]]
        else:
            return [0, [[], [], x[4]]]

T1006(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 99943]([d, len(x[0])])
    v4 = P[here + 1]([d, x])
    v5 = P[here + 2]([d, [[x[0], x[1], v4], v3]])
    v6 = P[here + 6]([d, [x[0], v3]])
    v7 = P[here - 99962]([d, v4])
    if v5:
        if v6[0]:
            if v7:
                return [[P[here - 99776]([d, [v4, v6[1]]]), v6[2]]]
            else:
                return [[v4, v6[2]]]
        else:
            if v7:
                return []
            else:
                return [[v4, []]]
    else:
        return []

T1007(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 99944]([d, len(x[0])])
    v4 = P[here - 99816]([d, [[x[0], x[0], v3], v3]])
    v5 = P[here - 99816]([d, [[x[1], x[1], v3], v3]])
    v6 = P[here - 99810]([d, v5])
    return P[here - 99777]([d, [v6, v4]])

T1008(P, here, a):
    d, x = a[0], a[1]
    return (x[0][1][x[0][2][x[1]]] = x[0][0][x[1]])

T1009(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [[x[0], x[1]], x[1]]])
    v4 = P[here - 99800]([d, [v3, x[1]]])
    v5 = P[here - 99794]([d, [[v3, x[1]], x[1]]])
    if (v4 < len(x[1])):
        v6 = P[here - 99797]([d, [[v3[v4], v4], x[1]]])
        v7 = P[here - 99970]([d, [v6, v5]])
        return [1, v6, v7]
    else:
        return [0]

T1010(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [[x[0][0], x[1]], x[0][1]]])

T1011(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 3]([d, x[1]])
    if (len(x[2]) - v3[1]):
        v4 = P[here + 129]([d, [(v3[1] - 1), x[2]]])
        v5 = P[here + 132]([d, [x[1], v4]])
        v6 = P[here + 140]([d, [0, v5[1], [x[2][(v3[1] - 1)], x[2][v3[1]]], (x[0] * x[0]), x[0]]])
        v7 = P[here + 64]([d, (x[0] * x[0])])
        return P[here + 163]([d, [[x[0], v3[0], v4, v6], v7]])
    else:
        return P[here + 126]([d, [(x[0] * x[0]), 0]])

T1012(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 3]([d, x[1]])
    v4 = P[here + 8]([d, [x[1], v3]])
    return P[here + 9]([d, [x[0], x[3], x[2], v4]])

T1013(P, here, a):
    d, x = a[0], a[1]
    if x[1]:
        if (x[1] < len(x[3])):
            return P[here + 29]([d, [x[2], x[3], x[0], x[1]]])
        else:
            return [0]
    else:
        return [0]

T1014(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 72]([d, [x, v3]])
    return [v3, v4[1]]

T1015(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 28]([d, x])
    v4 = P[here + 60]([d, x[0]])
    return P[here + 63]([d, [[x[0], v3], v4]])

T1016(P, here, a):
    d, x = a[0], a[1]
    return (x[0][0] < (2 * P[here + 65]([d, [x[0][1][x[1]], x[0][1]]])))

T1017(P, here, a):
    d, x = a[0], a[1]
    if (
        mul(
            ((x[1] mod x[0][0]) = (x[1] div x[0][0])),
            P[here + 160]([d, [(x[1] mod x[0][0]), x[0][2]]])
        )
    ):
        return (8 + P[here + 205]([d, [(x[1] mod x[0][0]), x[0][2]]]))
    else:
        return add(
            add(
                mul(
                    4,
                    mul(
                        P[here + 160]([d, [(x[1] mod x[0][0]), x[0][1]]]),
                        (1 - P[here + 160]([d, [(x[1] mod x[0][0]), x[0][2]]]))
                    )
                ),
                mul(
                    2,
                    mul(
                        P[here + 160]([d, [(x[1] div x[0][0]), x[0][1]]]),
                        (1 - P[here + 160]([d, [(x[1] div x[0][0]), x[0][2]]]))
                    )
                )
            ),
            P[here + 163]([d, [[(x[1] mod x[0][0]), (x[1] div x[0][0])], x[0][3]]])
        )

T1018(P, here, a):
    d, x = a[0], a[1]
    return ((x[1][0][0] = x[0][0]) * (x[1][0][1] = x[0][1]))

T1019(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 66]([d, x])
    return v3[1]

T1020(P, here, a):
    d, x = a[0], a[1]
    if (x[3] < len(x[2])):
        v3 = x[2][(x[3] - 1)]
        v4 = P[here + 1]([d, [x[1], x[0]]])
        return [2, [v4, P[here + 3]([d, [[x[1], x[0], v3], v3]]), v3]]
    else:
        return [0]

T1021(P, here, a):
    d, x = a[0], a[1]
    return P[here + 161]([d, [x, P[here + 53]([d, x[1]])]])

T1022(P, here, a):
    d, x = a[0], a[1]
    return P[here + 163]([d, [[x[0][0], x[0][1], x[1]], P[here + 52]([d, x[0][1]])]])

T1023(P, here, a):
    d, x = a[0], a[1]
    return x[0][0][(x[0][2] + (x[0][1] * x[1]))]

T1024(P, here, a):
    d, x = a[0], a[1]
    return x[0][0][P[here + 164]([d, x])]

T1025(P, here, a):
    d, x = a[0], a[1]
    return P[here + 166]([d, [x, P[here + 49]([d, x[0][2]])]])

T1026(P, here, a):
    d, x = a[0], a[1]
    return P[here - 2]([d, [x[0][0], x[0][1], x[1], x[1]]])

T1027(P, here, a):
    d, x = a[0], a[1]
    return ((3 * x[0][1]) < ((4 * P[here + 52]([d, [x[1], x[0][0]]])) + 1))

T1028(P, here, a):
    d, x = a[0], a[1]
    if P[here - 1]([d, x]):
        return sub(
            1,
            eq(
                P[here - 6](
                    [d, [x[0][0], x[0][1], (x[1] div x[0][0][2]), (x[1] mod x[0][0][2])]]
                ),
                x[0][4]
            )
        )
    else:
        return 0

T1029(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 166]([d, [[x[1], x[0][0][2]], P[here + 43]([d, x[0][0][2]])]])
    v4 = P[here + 169](
        [
            d,
            [
                [x[0][0], x[0][1], x[1], x[1][v3], 0],
                P[here + 43]([d, (x[0][0][2] * x[0][0][2])])
            ]
        ]
    )
    if (v4 < (x[0][0][2] * x[0][0][2])):
        return P[here + 172](
            [
                d,
                [
                    [
                        x[0][0],
                        x[0][1],
                        x[1],
                        x[1][v3],
                        P[here - 7](
                            [d, [x[0][0], x[0][1], (v4 div x[0][0][2]), (v4 mod x[0][0][2])]]
                        )
                    ],
                    P[here + 43]([d, (x[0][0][2] * x[0][0][2])])
                ]
            ]
        )
    else:
        return 0

T1030(P, here, a):
    d, x = a[0], a[1]
    if (x[0][1] < x[0][0][3]):
        if P[here + 162]([d, [[x[1], x[0][0][2]], P[here + 42]([d, x[0][0][2]])]]):
            if ((x[0][1] + 1) < x[0][0][3]):
                return P[here - 1]([d, x])
            else:
                return 0
        else:
            return 1
    else:
        return 0

T1031(P, here, a):
    d, x = a[0], a[1]
    return P[here - 1]([d, [x, P[here - 8]([d, x])]])

T1032(P, here, a):
    d, x = a[0], a[1]
    return P[here + 175]([d, [x, P[here + 40]([d, x[1]])]])

T1033(P, here, a):
    d, x = a[0], a[1]
    return P[here + 177]([d, [[x[0][0], x[0][1], x[1]], P[here + 39]([d, x[0][1]])]])

T1034(P, here, a):
    d, x = a[0], a[1]
    return (x[0][0][x[1]] = x[0][0][x[0][2]])

T1035(P, here, a):
    d, x = a[0], a[1]
    return P[here + 178]([d, [x, P[here + 37]([d, x[1]])]])

T1036(P, here, a):
    d, x = a[0], a[1]
    return P[here + 180]([d, [[x[0][0], x[0][1], x[1]], P[here + 36]([d, x[0][1]])]])

T1037(P, here, a):
    d, x = a[0], a[1]
    return P[here - 15]([d, [x[0][0][0], x[0][0][1], x[0][2], x[1]]])

T1038(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 15]([d, x])
    if P[here + 154]([d, [[v3, x[0][2]], P[here + 34]([d, x[0][2]])]]):
        v4 = v3[P[here + 157]([d, [[v3, x[0][2]], P[here + 34]([d, x[0][2]])]])]
        v5 = P[here - 3]([d, [x, x[0][2]]])
        return [2, [v5, v4, x[0][1][x[0][3]]]]
    else:
        v4 = P[here - 6]([d, [v3, x[0][2]]])
        return [1, v4, v3]

T1039(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 165]([d, [x, P[here + 33]([d, x[3]])]])
    if (v3 < x[3]):
        return P[here - 1]([d, [x, v3]])
    else:
        return [0]

T1040(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 64]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T1041(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, len(x[1]), 0, [x[0], 0, 0]]])

T1042(P, here, a):
    d, x = a[0], a[1]
    if x[2][2]:
        return x[2]
    else:
        v3 = P[here + 1]([d, [x[2][0], x[0][1][x[1]]]])
        if (len(v3[1]) = (len(x[0][1]) - x[1])):
            return [v3[0], (x[1] + 1), 0]
        else:
            return [x[2][0], x[1], 1]

T1043(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[0]])
    v4 = P[here + 33]([d, x[0][0]])
    v5 = P[here + 36]([d, [[v3, v3[x[1]]], v4]])
    v6 = P[here + 40]([d, [x[0], [x[1]]]])
    return [v6, v5]

T1044(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        return 1
    else:
        if P[here - 161]([d, [x[0][0], x[0][1][x[1]]]]):
            return 1
        else:
            return 0

T1045(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        return 1
    else:
        if P[here - 163]([d, [x[0][0], x[0][1][x[1]]]]):
            return 1
        else:
            return 0

T1046(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 162]([d, [x[0][0], x[0][1][x[1]]]])])

T1047(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 164]([d, [x[0][0], x[0][1][x[1]]]])])

T1048(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 167]([d, [x[0][0], x[0][1][x[1]]]])])

T1049(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        return 1
    else:
        if P[here - 169]([d, [x[0][0], x[0][1][x[1]]]]):
            return 1
        else:
            return 0

T1050(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 172]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T1051(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 173]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T1052(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        return 1
    else:
        if P[here - 175]([d, [x[0][0], x[0][1][x[1]]]]):
            return 1
        else:
            return 0

T1053(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 175]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T1054(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 176]([d, [x[0][0], x[0][1][x[1]]]])])

T1055(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 178]([d, [x[0][0], x[0][1][x[1]]]])])

T1056(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 179]([d, [x[0][0], x[0][1][x[1]]]])])

T1057(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1000]([d, x])

T1058(P, here, a):
    d, x = a[0], a[1]
    if (
        lt(
            (x[0][0][0][9] * x[0][0][0][9]),
            ((((x[0][0][1][1] * x[0][0][1][1]) * x[0][0][1][1]) * x[0][0][1][1]) * x[0][0][1][1])
        )
    ):
        v3 = P[here + 1000]([d, x])
        if v3[0]:
            return [1, v3[1], v3[2], [1, v3[3]]]
        else:
            return v3
    else:
        v3 = P[here + 2]([d, x])
        if v3[0]:
            return [1, v3[1], v3[2], [0, v3[3]]]
        else:
            return v3

T1059(P, here, a):
    d, x = a[0], a[1]
    if x[0][0]:
        v3 = P[here + 1000]([d, [x[0][1], x[1]]])
        if v3[0]:
            return [1, v3[1], v3[2], [1, v3[3]]]
        else:
            return v3
    else:
        v3 = P[here + 40]([d, [x[0][1], x[1]]])
        if v3[0]:
            return [1, v3[1], v3[2], [0, v3[3]]]
        else:
            return v3

T1060(P, here, a):
    d, x = a[0], a[1]
    v3 = x[2][1]
    v4 = x[3][1]
    v5 = x[4]
    v6 = P[here + 1]([d, v3])
    v7 = P[here + 1]([d, v4])
    v8 = len(v6)
    if (len(v7) = v8):
        return [1, 0, P[here + 9]([d, [[v3[0], v6, v8], [v4[0], v7, v8]]]), [v5, v3, v4, v6, v7]]
    else:
        return [0, [[], [], v5]]

T1061(P, here, a):
    d, x = a[0], a[1]
    return P[here + 4]([d, [x, P[here + 1]([d, len(x[0])])]])

T1062(P, here, a):
    d, x = a[0], a[1]
    v3 = (x[0][2] * x[0][2])
    v4 = P[here - 7]([d, v3])
    v5 = P[here + 1]([d, [x[0], x[1], v4]])
    v6 = P[here + 14]([d, [[x[0], v5], v4]])
    v7 = P[here + 14]([d, [[x[1], v5], v4]])
    v8 = P[here + 17]([d, x[0][2]])
    v9 = P[here + 26]([d, [[], v4]])
    return [v3, v8, v9, v6, v7, [], [], 0, 2, v3]

T1063(P, here, a):
    d, x = a[0], a[1]
    return P[here + 5]([d, [P[here + 1]([d, [x[0], x[2]]]), P[here + 1]([d, [x[1], x[2]]])]])

T1064(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][(x[1] div x[0][2])]
    v4 = x[0][1][(x[1] mod x[0][2])]
    return x[0][0][v3][v4]

T1065(P, here, a):
    d, x = a[0], a[1]
    return P[here - 4]([d, [P[here - 8]([d, [x[0][0], x[1]]]), x[0][1]]])

T1066(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 24]([d, (x * x)])
    return [(x * x), P[here - 11]([d, [[v3], P[here + 1]([d, [[x, v3], v3]])]])]

T1067(P, here, a):
    d, x = a[0], a[1]
    if len(x[1]):
        if P[here + 76]([d, x]):
            return P[here + 1]([d, x])
        else:
            return [0, [[], [], x[0][0]]]
    else:
        return [0, [[], [], x[0][0]]]

T1068(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 38]([d, len(x[0][1][0])])
    v4 = P[here + 1]([d, x[0][1]])
    v5 = P[here + 1]([d, x[0][2]])
    v6 = P[here - 25]([d, [x[0][3], v4]])
    v7 = P[here - 25]([d, [x[0][4], v5]])
    v8 = P[here + 6]([d, v6])
    v9 = len(x[0][3])
    v10 = P[here + 18]([d, [[v7, v8, v9, v3], x[1][0]]])
    v11 = P[here + 27]([d, [[v6, v8, v9, v3], x[1][1][1]]])
    v12 = P[here + 30]([d, [v4, v3, x[0][1]]])
    v13 = P[here - 25]([d, [v11, v12]])
    return P[here + 39]([d, [v10, v13, x[0][0]]])

T1069(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 61]([d, x])
    v4 = P[here + 62]([d, [[x, v3], v3]])
    return P[here + 70]([d, [[v3, v4], P[here - 39]([d, len(v3)])]])

T1070(P, here, a):
    d, x = a[0], a[1]
    if P[here - 37]([d, x]):
        return 0
    else:
        return 1

T1071(P, here, a):
    d, x = a[0], a[1]
    return P[here + 5](
        [
            d,
            [
                P[here + 5]([d, [x[0][0], P[here + 1]([d, [[x[1], x[0][2]], x[0][3]]])]]),
                x[0][1]
            ]
        ]
    )

T1072(P, here, a):
    d, x = a[0], a[1]
    if (x[1] < x[0][1]):
        return (x[0][0][(x[1] * (x[0][1] + 1))] div (x[0][1] + 1))
    else:
        return x[1]

T1073(P, here, a):
    d, x = a[0], a[1]
    v3 = len(x[0])
    return P[here + 1]([d, [[x[0], v3, x[1], x[2]], P[here - 68]([d, (v3 * v3)])]])

T1074(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1](
        [
            d,
            [
                [
                    x[0][0][(x[1] div x[0][1])],
                    if_value(
                        eq(
                            at(
                                x[0][3][0][x[0][0][(x[1] div x[0][1])]],
                                x[0][0][(x[1] div x[0][1])]
                            ),
                            at(
                                x[0][3][0][x[0][0][(x[1] mod x[0][1])]],
                                x[0][0][(x[1] mod x[0][1])]
                            )
                        ),
                        x[0][0][(x[1] mod x[0][1])],
                        x[0][0][(x[1] div x[0][1])]
                    )
                ],
                x[0][2]
            ]
        ]
    )

T1075(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [[], x[1]]])
    v4 = P[here + 5]([d, x[0]])
    if (v3 < len(x[1])):
        v5 = P[here + 18]([d, [x[1][v3], x[1]]])
        if v4:
            return [0, [[], [[P[here - 16]([d, [x[0], x[1][v3]]]), v5]], x[2]]]
        else:
            return [0, [[], [[x[0], v5]], x[2]]]
    else:
        if v4:
            return [0, [[], [], x[2]]]
        else:
            return [0, [[], [[x[0], x[1]]], x[2]]]

T1076(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 82]([d, len(x)])
    v4 = P[here + 1]([d, [[x, v3], v3]])
    return P[here + 9]([d, [0, v4, 0]])

T1077(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 95]([d, (2 * len(x[1]))])
    return P[here + 1]([d, [x, v3]])

T1078(P, here, a):
    d, x = a[0], a[1]
    if P[here - 17]([d, x[0][1][(x[1] div 2)]]):
        if (x[1] mod 2):
            return P[here - 38]([d, [x[0][0], x[0][1][(x[1] div 2)]]])
        else:
            return P[here - 38]([d, [x[0][1][(x[1] div 2)], x[0][0]]])
    else:
        if (x[1] mod 2):
            return P[here - 38]([d, [P[here - 38]([d, [x[0][0], x[0][1][(x[1] div 2)]]]), x[0][0]]])
        else:
            return x[0][1][(x[1] div 2)]

T1079(P, here, a):
    d, x = a[0], a[1]
    return P[here - 60]([d, [x, P[here - 100]([d, len(x[0])])]])

T1080(P, here, a):
    d, x = a[0], a[1]
    if (x[0][0][0][x[1]][x[1]] < x[0][0][0][x[0][1]][x[0][1]]):
        return 1
    else:
        if (x[0][0][0][x[1]][x[1]] = x[0][0][0][x[0][1]][x[0][1]]):
            return (x[1] < x[0][1])
        else:
            return 0

T1081(P, here, a):
    d, x = a[0], a[1]
    return x[0][0][P[here - 96]([d, [x[1], x[0][1]]])]

T1082(P, here, a):
    d, x = a[0], a[1]
    return P[here + 5](
        [
            d,
            [
                P[here + 1]([d, [x[0][1], P[here - 74]([d, x[0][1]])]]),
                P[here + 1]([d, [x[0][2], P[here - 74]([d, x[0][2]])]])
            ]
        ]
    )

T1083(P, here, a):
    d, x = a[0], a[1]
    return x[0][0][x[1]][x[1]]

T1084(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, x[2][1]])
    if (v3[1] < (len(v3[0]) * len(v3[0]))):
        v4 = P[here + 10]([d, [[x[2][1][0], v3[0], len(v3[0])], v3[1]]])
        return [0, [[], P[here + 16]([d, [x[2][1], x[3][1], v4]]), []]]
    else:
        v4 = P[here + 69]([d, len(x[2][1][0])])
        v5 = P[here + 23]([d, [x[2][1], v4]])
        if P[here + 12]([d, [[v5, len(v3[0])], v3[0]]]):
            return [0, [[], P[here + 21]([d, [x[2][1], x[3][1]]]), []]]
        else:
            v6 = P[here - 200940]([d, x[2][1]])
            return P[here + 22]([d, [x, v3[0], v5, v6]])

T1085(P, here, a):
    d, x = a[0], a[1]
    v3 = concat(x[0][2], [x[1]])
    if len(x[0][1]):
        return [1, 1, x[0][1][0], [x[0][0], [], v3]]
    else:
        return P[here + 235]([d, [x[0][0], v3]])

T1086(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 67]([d, len(x[0])])
    v4 = P[here + 1]([d, [x, v3]])
    v5 = P[here + 67]([d, (len(v4) * len(v4))])
    v6 = P[here + 4]([d, [[x, v4, len(x[0])], v5]])
    return [v4, v6]

T1087(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here + 22]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T1088(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [[x[0][0][0], x[0][1], len(x[0][1])], x[1]]])
    v4 = P[here + 2]([d, [x[0][0][0], x[0][0][1], v3, x[0][2], x[0][0][2]]])
    if ((x[1] div len(x[0][1])) = (x[1] mod len(x[0][1]))):
        return 0
    else:
        if (len(x[0][1]) < (2 * v4)):
            return 0
        else:
            return 1

T1089(P, here, a):
    d, x = a[0], a[1]
    return P[here + 113]([d, [P[here + 186]([d, [x[0], x[1], x[2], x[3]]]), x[4]]])

T1090(P, here, a):
    d, x = a[0], a[1]
    return (((3 * x[0][1]) < (4 * P[here + 109]([d, [x[0][0], x[1]]]))) = 0)

T1091(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 53]([d, len(x[0][0])])
    v4 = P[here + 181]([d, [x[0][0], x[0][1], x[2], len(x[0][0])]])
    v5 = P[here + 181]([d, [x[1][0], x[1][1], x[2], len(x[0][0])]])
    v6 = P[here + 1]([d, [[v5, x[1]], v3]])
    if v6:
        return P[here + 103]([d, [v4, v5]])
    else:
        return []

T1092(P, here, a):
    d, x = a[0], a[1]
    if P[here + 7]([d, [x[0][1], x[1]]]):
        return (1 < P[here + 104]([d, [x[0][0], x[1]]]))
    else:
        return 1

T1093(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 48]([d, len(x[0][0])])
    v4 = P[here + 2]([d, [x[0], v3]])
    v5 = P[here + 2]([d, [x[1], v3]])
    return P[here + 83]([d, [v4, v5]])

T1094(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 47]([d, x[0][0][0][1][1]])
    v4 = P[here + 1]([d, [x[0][3][1], v3]])
    v5 = P[here + 6]([d, [[x[2], x[3][0], x[3][1]], v3]])
    v6 = P[here + 6]([d, [[v4, x[3][0], x[3][1]], v3]])
    if P[here + 10]([d, [v5, v6]]):
        v7 = P[here + 11]([d, [v5, v6]])
        v8 = P[here + 12]([d, v5])
        v9 = P[here + 18]([d, [v5, v3]])
        v10 = P[here + 21]([d, [v5, v3]])
        v11 = P[here + 98977]([d, [x[0][0][0][0], x[0][0][0][1][1], x[0][0][0][2], v9, v10]])
        return P[here + 26](
            [
                d,
                [
                    x[0][0][0][0],
                    x[0][0][0][1][1],
                    x[0][2][1],
                    x[0][3][1],
                    x[3][2],
                    v7,
                    v8,
                    v11,
                    v3,
                    v5
                ]
            ]
        )
    else:
        return [0, [[], [], []]]

T1095(P, here, a):
    d, x = a[0], a[1]
    if P[here + 1]([d, x]):
        return ((2 * x[0][0][x[0][2]][x[1]]) + 1)
    else:
        return 0

T1096(P, here, a):
    d, x = a[0], a[1]
    if (x[0][0][x[1]] = ((2 * x[0][1]) + 1)):
        return 2
    else:
        if (x[0][0][x[1]] = ((2 * x[0][2]) + 1)):
            return 1
        else:
            return 0

T1097(P, here, a):
    d, x = a[0], a[1]
    return mul(
        (P[here + 93]([d, [2, x[0]]]) = P[here + 93]([d, [2, x[1]]])),
        (P[here + 93]([d, [1, x[0]]]) = P[here + 93]([d, [1, x[1]]]))
    )

T1098(P, here, a):
    d, x = a[0], a[1]
    return P[here + 71]([d, x])[0][0]

T1099(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 35]([d, len(x)])
    v4 = P[here + 1]([d, [x, v3]])
    return P[here + 5]([d, v4])

T1100(P, here, a):
    d, x = a[0], a[1]
    if (x[0][x[1]] = 2):
        return (x[1] + 1)
    else:
        return 0

T1101(P, here, a):
    d, x = a[0], a[1]
    return P[here + 65]([d, [x, x]])[0][1]

T1102(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 2]([d, [x[0][0], x[0][1][x[1]]]])])

T1103(P, here, a):
    d, x = a[0], a[1]
    return (x[0][x[1]] = 2)

T1104(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0], x[1], x[7][0], x[7][1]]])
    v4 = P[here + 2]([d, [x[0], v3[0], v3[1], x[2][0], x[3][0], x[4], x[1], x[7][1], x[5], x[8]]])
    if len(x[7][2]):
        v5 = P[here + 2](
            [d, [x[0], v3[0], v3[1], x[2][0], x[3][0], x[4], x[1], x[7][1], x[5], x[7][2][0]]]
        )
        return [1, 1, v4, [[x[1], x[5], x[6], v3[2], [x[8], x[7][2][0]]], [v5], []]]
    else:
        return [1, 1, v4, [[x[1], x[5], x[6], v3[2], [x[8]]], [], []]]

T1105(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, [x[0][0], x[2]]])
    v4 = P[here + 14]([d, [[x[0][0], x[1]], x[2]]])
    v5 = P[here + 20]([d, x[0][0]])
    v6 = P[here + 41]([d, [[x[0][2], x[3]], v5]])
    return [v3, v6, v4]

T1106(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 44]([d, [x[8], x[9]]])
    v4 = P[here + 19]([d, x[6]])
    v5 = P[here + 48]([d, [[x[3], x[5], x[6], v4], x[7]]])
    v6 = P[here + 48]([d, [[x[4], x[5], x[6], v3], x[7]]])
    return P[here + 53]([d, [x[0], x[1], x[2], v5, v6]])

T1107(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [0, x[1]]])
    return P[here + 5]([d, [x[0], v3]])

T1108(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [0, x[1]]])
    return P[here + 5]([d, [[x[0][1], x[0][0]], v3]])

T1109(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[0][0]])
    v4 = P[here + 1]([d, x[0][1]])
    v5 = P[here + 18]([d, [v4, x[1]]])
    return [x[0][0], P[here + 4]([d, x]), P[here + 4]([d, [x[0], v5]]), [x[0][0], [v3, v4]]]

T1110(P, here, a):
    d, x = a[0], a[1]
    return P[here - 16]([d, [(x[0][0] + x[0][1]), P[here + 1]([d, [x[0][0], x[1]]])]])

T1111(P, here, a):
    d, x = a[0], a[1]
    return (x[0][0][x[1]] * (0 < x[0][1][x[1]]))

T1112(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0][0], x[0][1], x[0][2], x[1], x[0][3]]])

T1113(P, here, a):
    d, x = a[0], a[1]
    if (x[3] = 0):
        return 0
    else:
        return (1 + (x[0][x[4][((x[3] - 1) div x[2])]][x[4][((x[3] - 1) mod x[2])]] = x[1]))

T1114(P, here, a):
    d, x = a[0], a[1]
    return [x[0][0], x[1], x[2], x[3], x[4], x[0][5], [], 0, 2, x[0][9]]

T1115(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 35]([d, len(x[0])])
    v4 = P[here + 1]([d, x])
    v5 = P[here + 2]([d, [[x[0], x[1], v4], v3]])
    v6 = P[here + 6]([d, [x[0], v3]])
    v7 = P[here + 80]([d, v4])
    if v5:
        if v6[0]:
            if v7:
                return [[P[here - 10]([d, [v4, v6[1]]]), v6[2]]]
            else:
                return [[v4, v6[2]]]
        else:
            if v7:
                return []
            else:
                return [[v4, []]]
    else:
        return []

T1116(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 36]([d, len(x[0])])
    v4 = P[here + 25]([d, [[x[0], x[0], v3], v3]])
    v5 = P[here + 25]([d, [[x[1], x[1], v3], v3]])
    v6 = P[here + 33]([d, v5])
    return P[here - 11]([d, [v6, v4]])

T1117(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [[x[0], x[1]], x[1]]])
    v4 = P[here + 45]([d, [v3, x[1]]])
    v5 = P[here + 54]([d, [[v3, x[1]], x[1]]])
    if (v4 < len(x[1])):
        v6 = P[here + 49]([d, [[v3[v4], v4], x[1]]])
        v7 = P[here + 69]([d, [v6, v5]])
        return [1, v6, v7]
    else:
        return [0]

T1118(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[0]])
    v4 = P[here + 1]([d, x[1]])
    v5 = P[here + 31]([d, [v3[1], v4[1]]])
    if v5:
        v6 = P[here + 36]([d, [x[0], v3[4]]])
        v7 = P[here + 40]([d, [[x[0][v6], v6], v3[4]]])
        v8 = P[here + 44]([d, v3])
        v9 = P[here + 60]([d, [v7, v8]])
        v10 = P[here - 25]([d, [v4[3], v3[2]]])
        v11 = P[here + 65]([d, v10])
        if v11:
            v12 = P[here - 25]([d, [v10, v7]])
        else:
            v12 = v10
        return [[v12, v9]]
    else:
        return []

T1119(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 51]([d, len(x)])
    v4 = P[here + 1]([d, [x, v3]])
    v5 = P[here + 10]([d, [[x, v4, v3], v3]])
    v6 = P[here + 18]([d, v5])
    return [x, v4, v5, v6, v3]

T1120(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0][x[1]], x[0]]])

T1121(P, here, a):
    d, x = a[0], a[1]
    return len(P[here + 1]([d, [[x[0][0], x[0][1], x[1]], x[0][2]]]))

T1122(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 81]([d, (len(x[0]) + 1)])
    return P[here + 1]([d, [x, v3]])

T1123(P, here, a):
    d, x = a[0], a[1]
    return (P[here - 29]([d, [x[1], x[0][0]]]) = P[here - 29]([d, [x[1], x[0][1]]]))

T1124(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [[x[0], x[4]], x[4]]])
    v4 = P[here - 94]([d, (len(x[4]) * len(x[4]))])
    v5 = P[here + 5]([d, [x, v4]])
    return P[here + 13]([d, [v3, v5]])

T1125(P, here, a):
    d, x = a[0], a[1]
    return P[here - 8]([d, [[x[0][0][x[1]], x[1]], x[0][1]]])

T1126(P, here, a):
    d, x = a[0], a[1]
    if (x[0][1][(x[1] div len(x[0][4]))] = x[0][1][(x[1] mod len(x[0][4]))]):
        return P[here + 1](
            [
                d,
                [
                    [
                        x[0][0],
                        x[0][2],
                        x[0][3],
                        x[0][0][(x[1] div len(x[0][4]))],
                        x[0][0][(x[1] mod len(x[0][4]))]
                    ],
                    x[0][4]
                ]
            ]
        )
    else:
        return x[0][4]

T1127(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 110]([d, (2 * len(x[1]))])
    return P[here + 1]([d, [x, v3]])

T1128(P, here, a):
    d, x = a[0], a[1]
    if P[here + 1]([d, x[0][1][(x[1] div 2)]]):
        if (x[1] mod 2):
            return P[here - 89]([d, [x[0][0], x[0][1][(x[1] div 2)]]])
        else:
            return P[here - 89]([d, [x[0][1][(x[1] div 2)], x[0][0]]])
    else:
        if (x[1] mod 2):
            return P[here - 89]([d, [P[here - 89]([d, [x[0][0], x[0][1][(x[1] div 2)]]]), x[0][0]]])
        else:
            return x[0][1][(x[1] div 2)]

T1129(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 115]([d, len(x)])
    v4 = P[here + 1]([d, [[x, v3], v3]])
    return P[here + 9]([d, [0, v4, 0]])

T1130(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 128]([d, x[3]])
    v4 = P[here - 128]([d, (x[3] * x[3])])
    v5 = [x[0], x[1], x[2], x[3], v3]
    v6 = P[here + 1]([d, [v5, v4]])
    return P[here + 7]([d, [x[3], v6]])

T1131(P, here, a):
    d, x = a[0], a[1]
    v3 = (x[1] div x[0][3])
    v4 = (x[1] mod x[0][3])
    return P[here + 1]([d, [[x[0][0], x[0][1], x[0][2], v3, v4], x[0][4]]])

T1132(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[0]])
    return P[here - 43]([d, [[x[0][3], (if v3 then x[0][4] else x[0][3])], x[1]]])

T1133(P, here, a):
    d, x = a[0], a[1]
    return mul(
        (x[0][x[3]][x[3]] = x[1]),
        mul(
            (x[0][x[4]][x[4]] = x[1]),
            (0 < ((x[0][x[3]][x[4]] = x[2]) + (x[0][x[4]][x[3]] = x[2])))
        )
    )

T1134(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 30]([d, [0, v3]])
    if len(v4):
        v5 = P[here + 34]([d, [0, v4]])
        v6 = P[here + 38]([d, [v5, v4[0][1][1], x[0][2]]])
        v7 = P[here + 42]([d, [[x[0][1], v6], v5]])
        return [0, [[], v7, []]]
    else:
        return [0, [[], [], []]]

T1135(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 168]([d, len(x[1])])
    return P[here + 1]([d, [x, v3]])

T1136(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0][0][3], x[0][1][x[1]], x[0][0][4][x[1]]]])

T1137(P, here, a):
    d, x = a[0], a[1]
    if len(x[1]):
        v3 = P[here + 1]([d, [x[0], x[1][0]]])
        v4 = P[here + 20]([d, [x[0], x[1][1], x[0][0]]])
        v5 = P[here - 148]([d, [x[2], v3]])
        return [v5, v4]
    else:
        return []

T1138(P, here, a):
    d, x = a[0], a[1]
    return [x[2], P[here + 1]([d, [x[0], x[1][1]]])]

T1139(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 136]([d, x[0][0]])
    v4 = P[here + 1]([d, [v3, x[0]]])
    v5 = P[here - 98]([d, [v4, x[1]]])
    return P[here - 98]([d, [v5, x[2]]])

T1140(P, here, a):
    d, x = a[0], a[1]
    return [P[here - 187]([d, [x[0][0], x[1]]]), x[0][1]]

T1141(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 27]([d, x])
    v4 = P[here + 28]([d, [x, v3]])
    if v4[4]:
        v5 = P[here + 16]([d, [x, v4]])
    else:
        v5 = P[here + 17]([d, [x, v4]])
    return P[here + 29]([d, [x, v3, v4, v5]])

T1142(P, here, a):
    d, x = a[0], a[1]
    if (x[1] < len(x[0])):
        return x[0][x[1]]
    else:
        return x[2]

T1143(P, here, a):
    d, x = a[0], a[1]
    return (P[here + 33]([d, [P[here - 3]([d, [x[0], x[1], 0]]), x[0]]]) < 3)

T1144(P, here, a):
    d, x = a[0], a[1]
    return ((P[here - 4]([d, [x[0][0], x[1], 0]]) = 1) * ((x[1] = x[0][1]) = 0))

T1145(P, here, a):
    d, x = a[0], a[1]
    v3 = (x[1] div x[0][4])
    v4 = (x[1] mod x[0][4])
    v5 = mul(
        ((v3 = v4) = 0),
        mul(
            (P[here - 5]([d, [x[0][0], v3, 0]]) = P[here - 5]([d, [x[0][0], v4, 0]])),
            (P[here - 5]([d, [x[0][1], v3, 0]]) = P[here - 5]([d, [x[0][1], v4, 0]]))
        )
    )
    return P[here + 239]([d, [[v3, v4, x[0][2], x[0][3], v5], x[0][5]]])

T1146(P, here, a):
    d, x = a[0], a[1]
    if (x[1] = x[0][0]):
        v3 = x[0][1]
    else:
        if (x[1] = x[0][1]):
            v3 = x[0][0]
        else:
            v3 = x[1]
    if x[0][4]:
        if (v3 = x[0][2]):
            return x[0][3]
        else:
            if (v3 = x[0][3]):
                return x[0][2]
            else:
                return v3
    else:
        return x[1]

T1147(P, here, a):
    d, x = a[0], a[1]
    return mul(
        (P[here - 7]([d, [x[0][0], x[1], 0]]) = 1),
        (P[here - 7]([d, [x[0][1], x[1], 0]]) = x[0][2])
    )

T1148(P, here, a):
    d, x = a[0], a[1]
    return P[here + 239]([d, [[x[0][0], x[0][1], P[here - 8]([d, [x[0][1], x[1], 0]])], x[0][2]]])

T1149(P, here, a):
    d, x = a[0], a[1]
    return ((P[here - 9]([d, [x[0][0], x[1], 0]]) = 1) * (P[here - 1]([d, x]) = x[1]))

T1150(P, here, a):
    d, x = a[0], a[1]
    return P[here + 22]([d, [P[here - 2]([d, x]), x[0][3]]])

T1151(P, here, a):
    d, x = a[0], a[1]
    return P[here - 11](
        [
            d,
            [
                x[0][0],
                P[here - 11]([d, [x[0][2], P[here - 11]([d, [x[0][1], x[1], 0]]), 0]]),
                0
            ]
        ]
    )

T1152(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 244]([d, [[x[0][0], x[0][1], x[1][0]], x[0][3]]])
    return [x[1][0], P[here + 216]([d, [x[0][2], [v3, x[1][1]]]])]

T1153(P, here, a):
    d, x = a[0], a[1]
    if (x[1] < x[0][1]):
        return P[here - 13]([d, [x[0][0], x[1], 0]])
    else:
        return x[1]

T1154(P, here, a):
    d, x = a[0], a[1]
    return P[here + 214]([d, [x[0][1], [P[here + 248]([d, [[x[1], x[0][0]], x[0][2]]]), x[1]]]])

T1155(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][0][6][0][1]
    v4 = P[here + 235]([d, [[x[0][0][2], v3, x[1][6]], x[1][6]]])
    v5 = P[here + 238]([d, [[x[0][0][2], v3, x[1][6], v4], x[1][6]]])
    v6 = len(v4)
    v7 = P[here + 14]([d, v6])
    v8 = P[here + 244]([d, [[v5, v4, v6, v7], x[0][2]]])
    v9 = P[here + 250]([d, [[x[0][1], v6, v7], x[1][3]]])
    return [P[here + 128]([d, [[x[0][0][0], (v6 + x[0][1])], v8, v9]]), v5]

T1156(P, here, a):
    d, x = a[0], a[1]
    return [P[here + 127]([d, [[x[0][0][0], x[0][1]], x[0][2], x[1][3]]]), []]

T1157(P, here, a):
    d, x = a[0], a[1]
    return (P[here - 17]([d, [x[1], 0, 0]]) = x[0])

T1158(P, here, a):
    d, x = a[0], a[1]
    return (P[here - 18]([d, [x[1], 1, 0]]) = x[0])

T1159(P, here, a):
    d, x = a[0], a[1]
    return mul(
        (P[here - 19]([d, [x[1], 1, 0]]) = x[0][0]),
        ((P[here - 19]([d, [x[1], 2, 0]]) = x[0][1]) = 0)
    )

T1160(P, here, a):
    d, x = a[0], a[1]
    return P[here - 20]([d, [x[0], P[here + 248]([d, [x[1], x[0]]]), []]])

T1161(P, here, a):
    d, x = a[0], a[1]
    return P[here - 21]([d, [x[0], P[here + 250]([d, [x[1], x[0]]]), []]])

T1162(P, here, a):
    d, x = a[0], a[1]
    return P[here - 22]([d, [x[0], P[here + 252]([d, [[x[1], x[2]], x[0]]]), []]])

T1163(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 2]([d, [x[0][0], (x[0][1] + x[1])]])
    v4 = P[here - 3]([d, [x[0][0], P[here - 23]([d, [x[0][2], P[here - 23]([d, [v3, 0, 0]]), 0]])]])
    v5 = P[here - 23]([d, [v4, 1, 0]])
    v6 = P[here - 23]([d, [v4, 2, 0]])
    return sub(
        if_value(
            (v5 = v6),
            v5,
            (let v7 =
                P[here - 3](
                    [
                        d,
                        [
                            x[0][0],
                            P[here - 23](
                                [
                                    d,
                                    [
                                        x[0][2],
                                        P[here - 23](
                                            [
                                                d,
                                                [
                                                    P[here - 1](
                                                        [
                                                            d,
                                                            [
                                                                x[0][0],
                                                                (x[0][1] + x[1]),
                                                                P[here - 23]([d, [v3, 2, 0]])
                                                            ]
                                                        ]
                                                    ),
                                                    0,
                                                    0
                                                ]
                                            ]
                                        ),
                                        0
                                    ]
                                ]
                            )
                        ]
                    ]
                )
             in
                if_value(
                    lt(
                        0,
                        add(
                            (v5 = P[here - 23]([d, [v7, 1, 0]])),
                            (v5 = P[here - 23]([d, [v7, 2, 0]]))
                        )
                    ),
                    v5,
                    v6
                )
            )
        ),
        x[0][1]
    )

T1164(P, here, a):
    d, x = a[0], a[1]
    return [x[1], P[here + 253]([d, [[x[0][0], x[0][1], x[1]], x[0][2]]])]

T1165(P, here, a):
    d, x = a[0], a[1]
    if (P[here - 25]([d, [x[0][0], x[1], 0]]) = 0):
        return 0
    else:
        v3 = P[here - 5]([d, [x[0][1], x[1]]])
        v4 = (P[here - 25]([d, [v3, 1, 0]]) - x[0][2])
        if x[0][6]:
            v5 = P[here - 25]([d, [x[0][8], x[1], 0]])
            if (
                mul(
                    (v5 < x[0][3]),
                    mul(
                        (P[here - 25]([d, [x[0][4], v5, 0]]) = 1),
                        (P[here - 25]([d, [x[0][5], v4, 0]]) = 1)
                    )
                )
            ):
                return ((1 + (v5 * x[0][3])) + v4)
            else:
                return 0
        else:
            v5 = (P[here - 25]([d, [v3, 2, 0]]) - x[0][2])
            if (
                mul(
                    (P[here - 25]([d, [x[0][4], v4, 0]]) = 1),
                    (P[here - 25]([d, [x[0][5], v5, 0]]) = 1)
                )
            ):
                return ((1 + (v4 * x[0][3])) + v5)
            else:
                if (
                    mul(
                        x[0][7],
                        mul(
                            (P[here - 25]([d, [x[0][4], v5, 0]]) = 1),
                            (P[here - 25]([d, [x[0][5], v4, 0]]) = 1)
                        )
                    )
                ):
                    return ((1 + (v5 * x[0][3])) + v4)
                else:
                    return 0

T1166(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][0]
    v4 = x[0][2]
    v5 = P[here + 6]([d, [1, v4]])
    v6 = P[here + 15]([d, [[v3, x[1]], x[2], [v5]]])
    v7 = P[here + 48]([d, [x[1], P[here + 203]([d, [0, v6]])]])
    v8 = P[here + 3]([d, x[1]])
    v9 = P[here + 209]([d, [v7, v8]])
    return [v5, v7, v8, v9]

T1167(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 27]([d, [x[1][3], 0, 0]])
    v4 = P[here - 27]([d, [x[1][3], (len(x[1][3]) - 1), 0]])
    v5 = P[here + 205](
        [
            d,
            [
                0,
                P[here + 79](
                    [
                        d,
                        [
                            [x[0][0][0], x[0][1]],
                            x[0][2],
                            [x[1][0], (x[0][0][0] + v3), (x[0][0][0] + v4)],
                            ((x[0][0][0] * x[0][1]) * x[0][1])
                        ]
                    ]
                )
            ]
        ]
    )
    v6 = P[here + 5]([d, [1, x[0][3]]])
    v7 = P[here + 211]([d, [[x[0][3], v6], x[1][2]]])
    v8 = P[here + 214](
        [
            d,
            [
                [x[0][3], x[0][4], v6, v7, x[0][1], x[1][2]],
                P[here + 2]([d, (x[0][1] * x[0][1])])
            ]
        ]
    )
    return [
        v3,
        v4,
        v5,
        v8,
        (len(x[1][3]) = 1),
        (P[here - 27]([d, [x[1][1], v3, 0]]) = P[here - 27]([d, [x[1][1], v4, 0]])),
        P[here + 2]([d, x[0][0][0]])
    ]
~~~
