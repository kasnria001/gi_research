# 子程序体 T1587–T1791

给定当前表 P、地址 here 和输入 a，按以下指令执行。下标到子程序体的对应关系见[目录](../procedures.md)。

~~~text
T1587(P, here, a):
    v1 = P[here + 11]([a[1][0][0], a[3], a[1][0][3], P[here + 1](a[2])])
    v2 = v1[1]
    if (len(v2) < a[2]):
        return P[here + 73]([a, P[here + 69]([0, v2])])
    else:
        v3 = P[here + 321](
            [
                a[1][0][0],
                P[here + 249]([a[1][0][0], a[2], P[here + 133]([a[1][0][0], a[2], v2])])
            ]
        )
        if (len(v3) < a[2]):
            return P[here + 73]([a, v3])
        else:
            v4 = P[here + 321](
                [
                    a[1][0][0],
                    P[here + 476]([a[1][0][0], a[2], P[here + 360]([a[1][0][0], a[2], v2])])[0]
                ]
            )
            if (len(v4) < a[2]):
                return P[here + 73]([a, v4])
            else:
                v5 = P[here + 321]([a[1][0][0], P[here + 69]([0, v2])])
                if (len(v5) < a[2]):
                    return P[here + 73]([a, v5])
                else:
                    return P[here + 160000]([a, v2])

T1588(P, here, a):
    v1 = P[here + 1]([[a[0], a[2], a[3]], [a[3]], [[[], []], []]])
    return P[here + 5]([[a[0], a[2], a[1]], (len(a[2]) * len(a[2])), v1])

T1589(P, here, a):
    v1 = P[here + 5]([[a[0][0], a[2], a[0][1]], a[0][2]])
    v2 = P[here + 21]([0, v1, []])
    v3 = P[here + 28]([a[0][0], a[1][0], [v2, []]])
    return [v3, (if (len(a[1][0][0]) < len(v3[0])) then concat(a[1][1], [v1]) else a[1][1])]

T1590(P, here, a):
    if (a[1] < len(a[2][1])):
        return P[here - 7]([[a[0][0], a[0][1], a[2][1][a[1]]], a[0][2], a[2]])
    else:
        return a[2]

T1591(P, here, a):
    return P[here + 1]([a[1], a[2]])

T1592(P, here, a):
    return [
        1,
        [a[0][0][1][1][0]],
        a[0][0][1],
        [P[here + 21]([a[0][1][0][0], P[here + 1]([a[0][1], a[1]])]), a[0][0][2]]
    ]

T1593(P, here, a):
    return P[here + 1]([a[0][1], P[here + 4]([[a[0][0][0], a[0][2], a[0][0][2]], a[1]])])

T1594(P, here, a):
    return P[here + 35]([0, P[here + 1](a)])

T1595(P, here, a):
    return a[1][1]

T1596(P, here, a):
    return P[here + 41](
        [
            [a[0], a[1], a[2]],
            P[here + 5]([a[0], P[here + 1]([[a[0], P[here + 76]([a[1], 0])], a[2]])])
        ]
    )

T1597(P, here, a):
    return P[here + 96](P[here + 75]([a[0][0], a[1], a[0][1]]))

T1598(P, here, a):
    return P[here + 7]([a[0], P[here + 1]([len(a[1]), a[1]]), [[], []]])[1]

T1599(P, here, a):
    return P[here + 1]([[a[0], a[2], P[here + 25]([a[1], 0]), a[3]], P[here + 28](a[1])])

T1600(P, here, a):
    return P[here + 8]([[a[0][0], P[here + 1]([a[1], a[0][1]]), a[0][2]], a[0][3]])

T1601(P, here, a):
    return P[here + 1]([a, (a[0] - 1), a[1]])

T1602(P, here, a):
    return P[here + 1]([a[0], a[2]])

T1603(P, here, a):
    return P[here + 1]([[], a, []])

T1604(P, here, a):
    return P[here + 1]([[a[0], a[1]], a[2], P[here + 62](a[1])])

T1605(P, here, a):
    return P[here + 1]([a[0][0], a[0][1], a[1], a[2]])

T1606(P, here, a):
    return P[here + 1](
        [a[0], a[1], a[2], P[here + 21]([a[0], P[here + 1]([a[0], a[1], a[3], a[2]])])]
    )

T1607(P, here, a):
    return P[here + 4]([[a[0], a[2], P[here + 1]([a[1], 0])], a[3]])

T1608(P, here, a):
    return P[here + 104](
        [
            a[0][0],
            1,
            (a[0][0] - 1),
            P[here + 96](P[here + 75]([a[0][0], a[1], a[0][1]])),
            P[here + 96](a[1])
        ]
    )

T1609(P, here, a):
    return P[here + 1]([[a[0], a[1]], a[2], P[here + 17]([0, [P[here + 143](a[1])]])])

T1610(P, here, a):
    return P[here + 1](P[here + 9]([[a[0][0], a[0][1], a[2]], a[1]]))

T1611(P, here, a):
    return P[here + 1]([0, P[here + 4]([[a[0][0], a[0][1], a[0][2], a[1]], P[here + 7](a[0][0])])])

T1612(P, here, a):
    v1 = a[0][1][a[1]]
    if P[here + 7]([a[0][0], v1]):
        return concat(a[2], [v1])
    else:
        return a[2]

T1613(P, here, a):
    return concat(a[2], [P[here + 5]([a[0][0], a[0][1][a[1]]])])

T1614(P, here, a):
    if len(a[1]):
        return 1
    else:
        return 0

T1615(P, here, a):
    return P[here + 1](
        [
            a[0][0],
            P[here + 40]([a[0][0], a[0][1], a[0][3], P[here + 97]([a[0][0], a[1], a[0][2]])])
        ]
    )

T1616(P, here, a):
    return P[here + 1]([a, P[here + 5](len(a[2]))])

T1617(P, here, a):
    return P[here + 4](
        [a[0][0], 1, (a[0][0] - a[0][1]), a[0][2][a[1]], P[here + 12]([len(a[0][2]), a[1]])]
    )

T1618(P, here, a):
    v1 = P[here + 550000](a)
    if (v1[0] = 2):
        v2 = P[here + 1430000]([a[0], a[1], v1[1]])
        if (v2[0] = 3):
            v3 = P[here + 530000]([a[0], v2[1]])
            if v3[0]:
                return v3
            else:
                return P[here]([a[0], v3[1]])
        else:
            return v2
    else:
        return v1

T1619(P, here, a):
    v1 = P[here + 10000]([0, a[2]])
    v2 = P[here + 40000]([a[0][1][0][0], v1])
    v3 = P[here + 50000]([(a[0][2] * a[0][2]), 0])
    return [a[0][0][0], a[0][1], a[0][1][0][0], v2, v3, a[0][0][1], a[0][0][0][0][0]]

T1620(P, here, a):
    return P[here + 10000](a[1])

T1621(P, here, a):
    v1 = a[1][1]
    return (P[here + 10000]([[a[0], v1], v1]) = len(v1))

T1622(P, here, a):
    if (a[2] < a[1]):
        return a[2]
    else:
        if P[here + 9998]([a[0][0], a[0][1][a[1]]]):
            return a[1]
        else:
            return (a[1] + 1)

T1623(P, here, a):
    return (P[here + 10000]([[a[0][0], a[1]], a[0][1]]) < len(a[0][1]))

T1624(P, here, a):
    v1 = P[here + 10000]([a[0][1], a[1]])
    v2 = P[here + 10000]([a[1], a[0][1]])
    if (
        P[here + 30000](
            [
                P[here + 20000]([a[0][0][0], a[0][0][1], v1]),
                P[here + 20000]([a[0][0][0], a[0][0][1], v2])
            ]
        )
    ):
        return 0
    else:
        return 1

T1625(P, here, a):
    v1 = P[here - 240000]([a[0], a[2]])
    return P[here + 1]([a[1], v1[3]])

T1626(P, here, a):
    return P[here + 9]([P[here + 1](a[0]), P[here + 1](a[1])])

T1627(P, here, a):
    v1 = P[here + 10000](a[0])
    if (len(v1[3][1][0]) < 2):
        return P[here + 20000]([a[0], v1, a[1]])
    else:
        return P[here + 30000]([a[0], v1])

T1628(P, here, a):
    v1 = [a[0][0], a[1], a[1][0][0], a[1][0][3], a[0][0][0][0], P[here + 30000]([a[2], 0])]
    v2 = [[a[0][0], a[1], a[0][4]], a[1][0][0], P[here + 40000]([[0], a[1][0][3]])]
    v3 = P[here + 60000](
        [
            v1,
            a[0][1][1],
            P[here + 50000]((if (v1[4] < 2) then 1 else (v1[4] - 1))),
            P[here + 40000]([[0], v1[5]]),
            (v1[4] + 1),
            v1[4]
        ]
    )
    v4 = P[here + 70000]([v2, v3[0], P[here + 50000](a[2]), [0, 0], v2[1], v1[4]])
    v5 = P[here + 80000]([a[1], P[here + 90000]([v2[1], 1, (v2[1] - 1), a[0][5], a[0][4]])])
    return [v1, v2, v3, v4, v5]

T1629(P, here, a):
    v1 = P[here + 130000]([a[1][1], a[0][0][1][1]])
    if (len(a[0][0][1][1]) - v1):
        return P[here + 150000]([a[0], a[1], a[2], a[0][0][1][1][v1]])
    else:
        if P[here + 170000]([a[1][4], a[1][0][3]]):
            return [0, [1, a[0][0][1][1][0], a[0][0][1]]]
        else:
            return [0, [0]]

T1630(P, here, a):
    v1 = [a[1][1], a[1][3][1], a[0][0][1][1][0], a[1][1][0], a[1][1][2], P[here + 30000](a[0][2])]
    v2 = P[here + 320000]([v1[0], v1[5], v1[1], a[1][4], v1[2]])
    v3 = P[here + 330000]([v1, a[0][0][1][1]])
    v4 = P[here + 20000]([P[here + 20000]([[v1[2]], a[1][3][0]]), v3])
    return [0, [1, v2[2], P[here + 190000]([a[0][0][1][0], v4])]]

T1631(P, here, a):
    return P[here + 1]([a, len(a[2]), 0, [a[1], []]])

T1632(P, here, a):
    v1 = P[here + 40020]([[a[0][0], a[0][2][a[1]]], a[2][0], a[0][3], a[0][4], a[0][5]])
    return [v1[1][1], concat(a[2][1], [v1[0]])]

T1633(P, here, a):
    v1 = P[here + 19994]([a[0][0][0], a[2], a[0][1][0]])
    if (P[here + 1]([v1, a[1]]) < len(a[1])):
        return a[1]
    else:
        return concat(a[1], [[v1, P[here + 5]([a[2], a[0][1][1]])]])

T1634(P, here, a):
    return (a[0][2] + P[here - 32]([P[here + 19961]([a[0][0], a[0][3], a[1][0]]), a[0][1]]))

T1635(P, here, a):
    v1 = P[here + 19993]([a[0][0][0], a[2], a[0][1][0]])
    if (P[here + 1]([v1, a[1]]) < len(a[1])):
        return a[1]
    else:
        return concat(a[1], [[v1, P[here + 5]([a[2], a[0][1][1]])]])

T1636(P, here, a):
    return (a[0][2] + P[here - 32]([P[here + 19960]([a[0][0], a[0][3], a[1][0]]), a[0][1]]))

T1637(P, here, a):
    v1 = P[here + 39]([a[1], a[2], a[0][4]])
    return P[here + 65]([[0], P[here + 49]([[a[0][2], v1[3], a[0][3]], a[3]])])

T1638(P, here, a):
    return P[here - 1]([a[0][0], (a[0][1] + 2), P[here + 3]([a[0][0], a[1]]), P[here + 61](a[2])])

T1639(P, here, a):
    return P[here - 2]([a[0], (a[1] + 2), a[2], a[0][5]])

T1640(P, here, a):
    return P[here + 39]([P[here + 1]([a[0], P[here + 65](a[2])]), a[1]])

T1641(P, here, a):
    return [a[0][2], a[0][3], 0, P[here + 1]([[a[0][0], a[0][1]], a[1]])]

T1642(P, here, a):
    return P[here + 1]([a[0][1], P[here - 390005]([a[0][0], a[1]])[3]])

T1643(P, here, a):
    return P[here + 1]([a, a[2], 0, a[1]])

T1644(P, here, a):
    if ((a[1] + 1) mod a[0][0]):
        return P[here + 4]([0, a[2], a[1], a[2]])
    else:
        return a[2]

T1645(P, here, a):
    return [a[0][0], a[0][1], a[0][2], P[here + 4]([[a[0][0], a[0][3], a[0][1]], a[1][3]])]

T1646(P, here, a):
    return P[here - 1]([a[1], a[2]])

T1647(P, here, a):
    if a[2]:
        v1 = P[here - 2]([a[0], a[1], a[1]])
        if (a[2] mod 2):
            v2 = P[here - 2]([a[0], a[1], a[3]])
        else:
            v2 = a[3]
        return P[here]([a[0], v1, (a[2] div 2), v2])
    else:
        return a[3]

T1648(P, here, a):
    v1 = P[here + 3]([a[0][0][0], a[1], a[0][0][2]])
    return [0, ((a[2][1] + v1[(a[0][1] + 1)]) mod a[0][0][1])]

T1649(P, here, a):
    return [0, a[2][a[1]]]

T1650(P, here, a):
    return P[here + 21](
        [a[0][1], 1, (a[0][1] - 1), a[1], P[here + 2](P[here + 1]([a[0][0], a[2], a[0][2]]))]
    )

T1651(P, here, a):
    v1 = P[here - 400031]([a[0], P[here + 1](a[1])])
    return P[here - 21]([[v1[0], v1[3], v1[1]], a[2]])

T1652(P, here, a):
    return sub(
        1,
        P[here + 30000](
            [
                P[here - 19996](P[here - 19997]([a[0][0], a[1], a[0][2]])),
                P[here - 19996](a[0][2])
            ]
        )
    )

T1653(P, here, a):
    v1 = P[here + 10000]([a[1][0], a[1][1], a[3]])
    v2 = P[here - 70000]([a[1][0][2], 1, 1, a[1][4], v1])
    if P[here + 20000]([v2, a[1][0][3]]):
        return [0, [0]]
    else:
        v3 = P[here + 30000]([a[1][0][2], a[1][0][3], a[2], v1, v2])
        v4 = P[here + 40000](
            [
                a[1][0],
                P[here - 110000](((a[1][0][4] - 2) + 1)),
                a[1][2][1],
                v3,
                a[0][0][1][1][0]
            ]
        )
        if v4[0]:
            return [
                0,
                [
                    1,
                    v4[2],
                    P[here + 50000](
                        [a[1][0][4], P[here - 120000]([[a[0][0][1][1][0]], a[1][2][0]])]
                    )
                ]
            ]
        else:
            return [0, [0]]

T1654(P, here, a):
    return P[here + 60000](
        [
            a[0][2],
            P[here + 50000]([a[0][2], 1, P[here - 49996]([a[0], a[2]])[3]]),
            P[here - 39996](P[here - 39997]([a[1][0], a[2], a[1][2]]))
        ]
    )

T1655(P, here, a):
    v1 = P[here + 50000]([[a[0], a[1], a[3]], a[2]])
    v2 = P[here + 90000]([a[0], v1, a[4]])
    v3 = P[here + 70000]([0, a[2]])
    v4 = P[here + 100000]([(len(a[1]) * len(a[1])), 0])
    v5 = P[here + 110003]([[a[0], v3, v4], v2])
    return [a[0], a[1], 0, P[here + 130000]([len(a[1]), len(a[1]), v5])]

T1656(P, here, a):
    return P[here + 1]([a, len(a[1]), 0, [1, a[3], a[4]]])

T1657(P, here, a):
    if a[2][0]:
        v1 = P[here - 80000]([a[0][0], a[0][1][a[1]], a[2][1]])
        v2 = P[here - 99994]([v1, a[0][2][a[1]]])
        if (v2 < len(a[0][2][a[1]])):
            v3 = a[0][2][a[1]][v2][1]
            return [1, P[here - 79999]([a[0][0], a[2][1], v3]), P[here + 129998]([a[2][2], v3])]
        else:
            return [0, a[2][1], a[2][2]]
    else:
        return a[2]

T1658(P, here, a):
    v1 = P[here + 2]([a[0], concat(a[1], [a[2]])])
    v2 = P[here + 38]([len(a[1]), v1])
    v3 = v1[v2]
    v4 = P[here + 41]([a[0], v3[len(a[1])]])
    return P[here + 49]([a[0], (a[0] - v4), 0, v3, v3])

T1659(P, here, a):
    return (0 < a[1][a[0]])

T1660(P, here, a):
    if (a[2] < a[1]):
        return a[2]
    else:
        if P[here - 39]([a[0][0], a[0][1][a[1]]]):
            return a[1]
        else:
            return (a[1] + 1)

T1661(P, here, a):
    v1 = P[here + 2](a[0])
    return P[here + 5]([a, v1])

T1662(P, here, a):
    if (a[2] < a[1]):
        return a[2]
    else:
        if P[here - 6]([a[0][0], a[0][1][a[1]]]):
            return a[1]
        else:
            return (a[1] + 1)

T1663(P, here, a):
    return P[here + 50003]([[a[0][0], a[1], a[0][1]], a[0][2]])

T1664(P, here, a):
    return P[here + 40000](a[1])

T1665(P, here, a):
    return P[here + 3]([a, P[here + 9](a[1])])

T1666(P, here, a):
    return P[here + 5]([a, P[here + 8](a[0][0])])

T1667(P, here, a):
    return a[0][0][2][((a[0][1] * a[0][0][0]) + a[1])]

T1668(P, here, a):
    return concat(a[2], [P[here - 4]([a[0][0], a[0][1][a[1]]])])

T1669(P, here, a):
    if a[2][0]:
        v1 = P[here - 210001]([a[0][0], a[0][1][a[1]], a[2][1]])
        v2 = P[here - 229994]([v1, a[0][2][a[1]]])
        if (v2 < len(a[0][2][a[1]])):
            v3 = a[0][2][a[1]][v2][1]
            return [1, P[here - 210000]([a[0][0], a[2][1], v3]), P[here - 10002]([a[2][2], v3])]
        else:
            return [0, a[2][1], a[2][2]]
    else:
        return a[2]

T1670(P, here, a):
    v1 = P[here - 229996](P[here - 229997]([a[0][3], P[here - 229968](a[1]), a[0][4]]))
    v2 = P[here - 20000]([a[0][0], a[0][5], a[0][1], v1, a[0][2]])
    return P[here - 30000]([a[1], v2[2]])

T1671(P, here, a):
    v1 = P[here + 10000](a[1])
    if v1[0]:
        v2 = P[here + 2030000]([a[0], v1[1]])
        if (v2[0] = 2):
            return P[here + 3870000]([a[0], v1[1], v2])
        else:
            return v2
    else:
        return v1

T1672(P, here, a):
    v1 = P[here + 1910000](a)
    v2 = P[here + 1970000]([v1, a[3]])
    if P[here + 1670000]([v1, v2]):
        return [0, P[here + 1720000]([v1, a[1], P[here + 1800000](v2[1])])]
    else:
        return P[here + 1900000]([v1, a, v2])

T1673(P, here, a):
    v1 = P[here + 10000]([a[0], a[1]])
    v2 = P[here + 70000](
        [
            a[0][1][0][0],
            P[here + 80000](
                [a[0][1][0][0], a[0][2], P[here + 90000]([a[0][1][0][0], a[0][2], v1])]
            )
        ]
    )
    if (len(v2) < a[0][2]):
        return P[here + 120000]([a[0], v2])
    else:
        v3 = P[here + 100000](
            [a[0][1][0][0], a[0][2], P[here + 110000]([a[0][1][0][0], a[0][2], v1])]
        )
        if (len(v3) < 2):
            return [2, v1]
        else:
            return P[here + 130000]([a[0], v3])

T1674(P, here, a):
    v1 = P[here + 10000]([[a[0][0][0], a[0][1]], a[1][1]])
    v2 = P[here + 40000](a[0][2])
    return P[here + 50000]([a[0][1][0][0], v1, a[0][1][0][3], v2])[1]

T1675(P, here, a):
    return P[here + 10000]([a[0][0], a[0][1], a[1]])

T1676(P, here, a):
    v1 = P[here - 700000]([a[0], a[2]])
    return P[here + 1]([a[1], v1[3]])

T1677(P, here, a):
    v1 = P[here + 20000]([a[0][1][0][0], a[0][3], a[0][1][0][3], P[here + 10000](a[0][2])])[1]
    v2 = P[here + 40000]([[a[0][1][0][0], a[0][2], a[1][0]], v1])
    if (len(v2) < a[0][2]):
        return P[here + 30000]([a[0], v2])
    else:
        return P[here + 100000]([a[0], a[1]])

T1678(P, here, a):
    return P[here + 50000]([a[0][0], P[here + 40000](P[here + 10000]([a[0], a[1]]))])

T1679(P, here, a):
    return P[here + 10000]([a[0][0], a[0][1], a[1], a[0][2]])

T1680(P, here, a):
    v1 = P[here + 30000]([[a[0][1][0][0], a[0][2]], a[1], a[0][3]])
    v2 = primitive(2, v1)
    v3 = P[here + 230000]([a[1], v2])
    v4 = P[here + 10000]([(len(v3) + 1), 278, 1])
    return P[here + 320000]([a[0], v3, v4])

T1681(P, here, a):
    return P[here + 9998]([a[0][0], a[1], a[2]])

T1682(P, here, a):
    return (a[2] * a[0])

T1683(P, here, a):
    v1 = P[here + 10000]([a[0], a[1]])
    v2 = P[here + 60000]([[a[0], v1], a[2]])
    return [len(a[1]), v2]

T1684(P, here, a):
    return P[here + 30000]([[1], P[here + 20000](P[here + 10000]([a[0][0], a[0][1], a[1]]))])

T1685(P, here, a):
    return P[here + 35]([[a[0], P[here + 1]([a[0], a[2]]), a[1]], P[here + 54](a[1])])

T1686(P, here, a):
    return P[here + 1]([a[0][0], a[0][1], [P[here + 13]([a[0][2], a[1]]), []]])[0]

T1687(P, here, a):
    return P[here + 10000]([[[a[0][0][0], a[0][0][1], a[1]], a[0][1]], a[0][1]])

T1688(P, here, a):
    return P[here + 90000]([P[here + 10000]([a[0][0], a[1]]), a[0][1]])

T1689(P, here, a):
    v1 = P[here + 20000]([a[0][1], a[0][1], P[here + 10000](a[1])])
    v2 = P[here + 30000]([a[0][0], v1])
    v3 = P[here + 40000]([a[0][0], a[0][1], a[0][2], v2])
    v4 = P[here + 50000]([a[0][0], a[0][1], v3])
    return P[here + 70000]([[1], P[here + 60000](v4)])

T1690(P, here, a):
    v1 = P[here + 10000](len(a[0]))
    v2 = P[here + 20000]([[a[0], a[1]], v1])
    return P[here + 70000]([0, v2])

T1691(P, here, a):
    return P[here + 30000](P[here + 10000]([[a[0], a[1]], P[here - 20000](len(a[0][0]))]))

T1692(P, here, a):
    if (a[0][0][1][a[1]] = a[0][1]):
        return a[0][0][0][a[1]]
    else:
        return []

T1693(P, here, a):
    v1 = a[0][1][a[1]]
    if P[here + 9998]([a[0][0], v1]):
        return concat(a[2], [v1])
    else:
        return a[2]

T1694(P, here, a):
    v1 = [[a[0][0][0], a[0][1]], a[0][1][0][0], a[0][2]]
    v2 = P[here + 40000]([[0], P[here + 30000](P[here + 10000]([[a[0][1][0][0], a[0][2]], a[1]]))])
    v3 = P[here + 60022]([v1, P[here + 50000](a[0][0][1][1]), v2, a[2], a[0][0][1][0]])
    return [
        1,
        P[here + 80000]([0, v3[0]]),
        v3[1],
        P[here + 40000](
            [
                P[here + 100000](
                    [
                        [a[0][1], a[0][1][0][0], a[1], len(a[1])],
                        P[here + 120000]((len(a[1]) - 1))
                    ]
                ),
                [a[0][0][2]]
            ]
        )
    ]

T1695(P, here, a):
    return P[here + 130000]([[1], P[here + 120000](P[here + 110000]([a[0][0], a[0][1], a[1]]))])

T1696(P, here, a):
    v1 = P[here + 9993]([a[0][0][0], a[2], a[0][1][0]])
    if (P[here + 1]([v1, a[1]]) < len(a[1])):
        return a[1]
    else:
        return concat(a[1], [[v1, P[here + 5]([a[2], a[0][1][1]])]])

T1697(P, here, a):
    return (a[0][2] + P[here - 32]([P[here + 9960]([a[0][0], a[0][3], a[1][0]]), a[0][1]]))

T1698(P, here, a):
    v1 = P[here + 130000]([a[0][0], a[1]])
    v2 = P[here + 150000](a[2])
    v3 = P[here + 160000]([((a[0][2] * a[0][2]) + 1), (len(v2) div ((a[0][2] * a[0][2]) + 1)), v2])
    return P[here + 250000]([[0], P[here + 240000](P[here + 170000]([[a[0][1], a[0][2], v1], v3]))])

T1699(P, here, a):
    return P[here + 80000](
        [
            a[0][1],
            P[here + 70000](
                [
                    a[0][0],
                    P[here + 60000](P[here + 50000]([((a[0][3] - 1) - a[1]), a[0][2]]))
                ]
            )
        ]
    )

T1700(P, here, a):
    return P[here + 10000]([a[0][1], P[here - 1410000]([a[0][0], a[1]])[3]])

T1701(P, here, a):
    v1 = P[here + 270000](
        [
            [
                a[0][0][0],
                a[0][0][1],
                a[0][0][2],
                a[0][0][3],
                a[0][1],
                a[1],
                a[0][0][1],
                [],
                [],
                0,
                a[2]
            ],
            a[1][1]
        ]
    )
    v2 = [a[0], a[1], a[2], v1[2], v1[1]]
    v3 = P[here + 10000](v2)
    if P[here + 70000]([v3, v1[2]]):
        return [1, v1[1], v1[2], [a[0][0][2]]]
    else:
        return [3, v2]

T1702(P, here, a):
    v1 = P[here - 1670000]([a[0], a[2]])
    return P[here + 1]([a[1], v1[3]])

T1703(P, here, a):
    v1 = P[here + 10000](a[2])
    v2 = P[here + 20000]([a[0][3], a[0][3], v1])
    v3 = P[here + 30000]([a[0][0], a[0][1], a[1]])
    v4 = P[here + 30000]([a[0][0], a[0][1], P[here + 40000](a[1])])
    v5 = P[here + 50000]([[a[0][2], v3, a[0][4]], v2])
    v6 = P[here + 50000]([[a[0][2], v5, a[0][4]], v4])
    return P[here + 70000]([[0], P[here + 60000](v6)])

T1704(P, here, a):
    v1 = P[here - 1720000]([a[0], a[2]])
    return P[here + 1]([a[1], v1[3]])

T1705(P, here, a):
    v1 = P[here - 70000](P[here - 70000](a[2]))
    v2 = P[here - 60000]([((a[0][3] * a[0][3]) + 1), a[2][1], v1])
    v3 = P[here + 10000]([[a[0], a[1]], v2])
    return P[here - 10000]([[0, a[2][1]], P[here + 30000](v3)])

T1706(P, here, a):
    return P[here - 100000]([a[0][0], a[0][1], a[1]])

T1707(P, here, a):
    v1 = [a[0][0], a[0][4], a[0][4][0][0], len(a[0][4][0][3]), a[0][4][0][3]]
    v2 = P[here + 10000]([[a[0][0], a[0][4]], a[1]])
    v3 = P[here + 40022]([v1, a[0][6][1], v2, len(a[0][4][0][3]), a[0][6][0]])
    return [2, P[here + 50000]([0, v3[0]]), v3[1]]

T1708(P, here, a):
    return P[here - 60000]([[0, len(a[1])], P[here - 20000](P[here + 10000]([a[0], a[1]]))])

T1709(P, here, a):
    return P[here - 80000]([[0], P[here - 90000](P[here - 120000]([a[0][0], a[0][1], a[1]]))])

T1710(P, here, a):
    v1 = P[here - 80007]([a[0][0][0], a[2], a[0][1][0]])
    if (P[here + 1]([v1, a[1]]) < len(a[1])):
        return a[1]
    else:
        return concat(a[1], [[v1, P[here + 5]([a[2], a[0][1][1]])]])

T1711(P, here, a):
    return (a[0][2] + P[here - 32]([P[here - 80040]([a[0][0], a[0][3], a[1][0]]), a[0][1]]))

T1712(P, here, a):
    v1 = P[here + 100000]([a[0], a[1]])
    return P[here + 10000]([[a[0], a[2], a[3]], a[4], [[a[1], v1]]])

T1713(P, here, a):
    return P[here + 10000]([a[0], a[2], a[2]])

T1714(P, here, a):
    return P[here + 10000]([[a[0][0], a[2][0], a[0][1]], a[0][2], a[1]])

T1715(P, here, a):
    v1 = P[here + 10000]([a[2], a[0][1]])
    v2 = P[here + 40000]([a[0][0], v1])
    if (len(a[1]) < a[0][2]):
        if (P[here + 90000]([v2, a[1]]) < len(a[1])):
            return a[1]
        else:
            return concat(a[1], [[v1, v2]])
    else:
        return a[1]

T1716(P, here, a):
    return P[here + 10000]([P[here + 10000]([a[0], a[1]]), P[here + 20000](a[0])])

T1717(P, here, a):
    return P[here + 10000]([[a[0], a[1]], a[0][1]])

T1718(P, here, a):
    v1 = P[here + 10000]([a[0][1], a[1]])
    v2 = P[here + 20000]([a[0][0][0][0], a[0][0][0][1], v1])
    return P[here + 40000]([v2, a[0][0][2]])

T1719(P, here, a):
    return P[here - 50000](
        [
            P[here - 50000]([a[0], a[1]]),
            P[here - 50000]([P[here - 40000](a[0]), P[here - 40000](a[1])])
        ]
    )

T1720(P, here, a):
    v1 = P[here - 2020000]([a[0], a[2]])
    return P[here + 1]([a[1], v1[3]])

T1721(P, here, a):
    if (a[2] < a[1]):
        return a[2]
    else:
        if P[here + 19998]([a[0][0], a[0][1][a[1]]]):
            return a[1]
        else:
            return (a[1] + 1)

T1722(P, here, a):
    if (a[2] < a[1]):
        return a[2]
    else:
        if P[here + 29998]([a[0][0], a[0][1][a[1]]]):
            return a[1]
        else:
            return (a[1] + 1)

T1723(P, here, a):
    return P[here + 10000]([a[0], a[1][1]])

T1724(P, here, a):
    v1 = P[here - 200000]([a[0][0], a[1], a[0][1], a[0][2], a[0][3]])
    return P[here + 10000]([a[0][4], v1, [[], []]])

T1725(P, here, a):
    v1 = P[here + 10000]([a[0], a[1][0], [a[2][1], []]])
    if v1[0]:
        return [v1[1], concat(a[1][1], [a[2][0]])]
    else:
        return a[1]

T1726(P, here, a):
    if P[here + 10000]([a[0], a[1]]):
        return 0
    else:
        return 1

T1727(P, here, a):
    v1 = P[here + 1]([a[0][0], a[0][1], a[1]])
    return P[here + 2]([a[0][2], a[0][3], a[0][4], v1])

T1728(P, here, a):
    v1 = P[here - 2130001]([a[0], a[2]])
    return P[here + 25]([a[1], v1[3]])

T1729(P, here, a):
    return P[here + 21]([P[here + 9]([a[0], a[1], [P[here + 1](a[3]), []]])[0], a[2]])

T1730(P, here, a):
    v1 = P[here + 100000](a[1])
    v2 = P[here + 100000](a[0])
    return P[here + 10000]([[v1, v2], a[2], [v1]])

T1731(P, here, a):
    return P[here + 70000](P[here + 10000]([[a[2], a[0][0], a[0][1]], a[1]]))

T1732(P, here, a):
    return P[here + 10000]([[a[1], a[0][0], a[0][1]], a[0][2]])

T1733(P, here, a):
    return P[here + 20000]([a[0][0], P[here + 10000]([0, a[0][1], a[1], a[0][2]])])

T1734(P, here, a):
    if a[2]:
        v1 = P[here + 1]([a[0], a[1], a[1]])
        if (a[2] mod 2):
            v2 = P[here + 1]([a[0], a[1], a[3]])
        else:
            v2 = a[3]
        return P[here]([a[0], v1, (a[2] div 2), v2])
    else:
        return a[3]

T1735(P, here, a):
    return P[here + 10000]([a[0], a[2], a[1]])

T1736(P, here, a):
    v1 = P[here - 190000]([a[0], a[2]])
    v2 = P[here - 130000]([a[0][4], a[0][0][0][6], v1[1]])
    v3 = P[here + 10000]([[a[0], len(v1[1])], v2])
    if (v3 < len(v2)):
        return v2[v3]
    else:
        return a[2]

T1737(P, here, a):
    if P[here - 170000]([a[0][0][0][0], a[1]]):
        return (len(P[here - 210000]([a[0][0], a[1]])[1]) < a[0][1])
    else:
        return 0

T1738(P, here, a):
    v1 = P[here - 220000]([a[0], a[1]])
    v2 = P[here + 10000]([a[0][0][0][6], v1[1]])
    return [P[here + 20000]([a[0][0][0], v2]), v2]

T1739(P, here, a):
    v1 = P[here - 400000]([a[0][1], a[1]])
    v2 = P[here - 400000]([a[1], a[0][1]])
    if (
        P[here - 290000](
            [
                P[here - 340000]([a[0][0][0], a[0][0][1], v1]),
                P[here - 340000]([a[0][0][0], a[0][0][1], v2])
            ]
        )
    ):
        return 0
    else:
        return 1

T1740(P, here, a):
    return P[here - 60000](
        [a[0][6], primitive(3, [a[0][5], [a[0][6], P[here + 10000]([a[1][1], a[2]])]])]
    )

T1741(P, here, a):
    v1 = [a[2], (len(a[0][4]) + 1), a[0][5][1], (len(a[0][4]) + 1), a[3][1]]
    v2 = P[here - 140000]([v1, a[3][0], (len(a[0][4]) + 1)])
    v3 = P[here - 90000]([v1, v2])
    if v3[0]:
        return [0, P[here - 20000]([a[0], a[1][1], [v2]])]
    else:
        return [
            1,
            [
                a[1][0][0][0],
                a[1][0][0][1],
                a[1][0][0][2],
                a[1][0][0][3],
                a[1][0][1],
                a[1][1],
                a[1][3],
                a[1][4],
                v3[1][1],
                a[3][1],
                a[1][2]
            ]
        ]

T1742(P, here, a):
    v1 = a[1][1]
    v2 = P[here - 70000]([[a[0], v1], v1])
    return [v2, P[here - 50000]([[a[0], v1[v2]], v1])]

T1743(P, here, a):
    return P[here - 450000](
        [
            P[here - 450000]([a[0], a[1]]),
            P[here - 450000]([P[here - 440000](a[0]), P[here - 440000](a[1])])
        ]
    )

T1744(P, here, a):
    v1 = P[here - 180000](a[0][6])
    return P[here + 10000]([[a[0], a[1], v1], P[here - 180000](a[2])])

T1745(P, here, a):
    return P[here - 420000]([a[0][0][0], a[0][0][1], P[here - 230000]([0, a[0][1], a[1], a[0][2]])])

T1746(P, here, a):
    v1 = P[here + 10000]([a[0], a[0][1]])
    v2 = P[here + 20000]([a[2], v1])
    v3 = P[here + 30000]([a[1], v2])
    if (v3 < len(v2)):
        return [1, P[here + 50000]([[a[1][1], v2[v3], a[1][2]], a[1][3], a[1][2]])]
    else:
        return [0, a[1][2]]

T1747(P, here, a):
    return concat(a[2], [P[here - 490002]([a[0][0], a[0][1][a[1]]])])

T1748(P, here, a):
    return P[here - 380000](
        [a[0][0], P[here + 10000]([[a[0][1], a[1], a[0][2]], a[0][3], a[0][2]])]
    )

T1749(P, here, a):
    return P[here - 550003]([a[2], P[here - 300003]([0, a[0][0][a[1]], a[0][1][a[1]], a[0][2]])])

T1750(P, here, a):
    v1 = P[here - 120000]([a[0], a[2]])
    v2 = a[2][1]
    v3 = P[here - 110000]([v2[v1[0]], v2[v1[1]]])
    v4 = P[here - 100000]([a[0], v3, a[3][1]])
    v5 = P[here - 70000](v2)
    v6 = [a[0], v5, v4]
    v7 = [a[0], v5, v2[0], len(v5)]
    v8 = P[here - 60000]([v6, v7, a[3][1]])
    if v8[0]:
        return [0, P[here - 150000]([a[0], a[1][1], [v8[1]]])]
    else:
        return P[here - 130000]([a[0], a[1], v6, a[3]])

T1751(P, here, a):
    if (a[2] < a[1]):
        return a[2]
    else:
        if P[here - 410002]([a[0][0], a[0][1][a[1]]]):
            return a[1]
        else:
            return (a[1] + 1)

T1752(P, here, a):
    v1 = P[here + 1]([a[0], (a[0][6] - 1), [0, a[1], 0]])
    v2 = v1[1]
    v3 = P[here + 5]([[a[0], v2], P[here + 13](a[0][6])])
    v4 = (v3 + 1)
    v5 = P[here + 9]([v4, P[here + 13](v4)])
    v6 = (v5 + 2)
    return [P[here + 16]([0, v2, ((v4 div v6) - 1), v2]), v6]

T1753(P, here, a):
    if a[2][0]:
        return a[2]
    else:
        v1 = P[here + 12]([0, a[2][1], (1 + a[1]), a[2][1]])
        if P[here + 18]([a[0], v1]):
            return [1, a[2][1], (2 + a[1])]
        else:
            return [0, v1, 0]

T1754(P, here, a):
    return P[here + 14]([a[0][0], P[here + 8]([0, a[0][1], a[1], a[0][1]])])

T1755(P, here, a):
    return ((a[0] mod (a[1] + 2)) = 0)

T1756(P, here, a):
    v1 = P[here - 2540023]([a[0], a[2]])
    return P[here + 25]([a[1], v1[3]])

T1757(P, here, a):
    v1 = P[here - 20000]([a[0], a[2][1]])
    v2 = a[2][1][v1]
    v3 = P[here - 10000]([a[0], v2])
    v4 = P[here - 240000]([a[0][6], []])
    v5 = P[here - 180000]([a[0], v4, [v3[0]]])
    if P[here - 230000]([a[0], v5]):
        return [0, P[here - 180000]([a[0], a[1][1], P[here - 100000](v5[1])])]
    else:
        return P[here - 30000]([a[0], a[1], v5, v3])

T1758(P, here, a):
    return P[here + 1]([a[0], ((a[0][6] * a[0][6]) + 1), [a[1], a[1]]])[1]

T1759(P, here, a):
    v1 = P[here - 310004]([a[0][6], primitive(4, a[2][0])])
    if P[here + 19996]([a[0], v1]):
        return [v1, v1]
    else:
        return [v1, a[2][1]]

T1760(P, here, a):
    return (P[here + 10000]([a[0], a[1][1]]) < len(a[1][1]))

T1761(P, here, a):
    if (a[2] < a[1]):
        return a[2]
    else:
        if P[here - 530002]([a[0][0], a[0][1][a[1]]]):
            return a[1]
        else:
            return (a[1] + 1)

T1762(P, here, a):
    return P[here + 1]([0, a, a[2], a])

T1763(P, here, a):
    v1 = P[here + 10000](a[1])
    if len(v1[2]):
        v2 = P[here + 580000]([a[1], v1[2]])
        v3 = P[here + 310000]([(len(v2) + 1), 278, 1])
        return P[here + 670000]([a[0], v2, v3])
    else:
        return P[here + 510000]([a[1], v1[1]])

T1764(P, here, a):
    v1 = P[here + 230000](a)
    v2 = P[here + 290000]([v1, a[9]])
    v3 = P[here + 320000]([[v1, a[9]], a[8]])
    v4 = P[here + 10000]([a[9], v1[6], v3])
    v5 = P[here + 350000]([v2, v4])
    return [v2, v3, v5]

T1765(P, here, a):
    v1 = P[here - 110000]([a[0][1], a[0][0][6], a[1]])
    return P[here + 10000]([[a[0][0], a[2]], v1])

T1766(P, here, a):
    if a[2]:
        return 1
    else:
        if P[here + 9998]([a[0][0], a[0][1][a[1]]]):
            return 1
        else:
            return 0

T1767(P, here, a):
    return P[here + 20000]([a[0][0], P[here - 50000]([P[here + 10000](a[1]), a[0][1]])])

T1768(P, here, a):
    v1 = P[here - 2840001]([a[0], a[2]])
    return P[here + 25]([a[1], v1[3]])

T1769(P, here, a):
    v1 = P[here - 90000]([0, a[1], a[0][1], a[0][0][5][1][0]])
    v2 = P[here - 90000]([0, a[1], a[0][2], a[0][0][5][1][0]])
    if P[here - 10000]([a[0][0], v1]):
        if a[0][3]:
            return P[here + 50000](
                [
                    P[here + 40000]([a[0][0][0], a[0][0][1], v2]),
                    P[here + 40000]([a[0][0][0], a[0][0][1], a[0][0][5][1][0]])
                ]
            )
        else:
            return 1
    else:
        return 0

T1770(P, here, a):
    v1 = P[here - 110000]([a[0][1], a[1]])
    v2 = P[here - 110000]([a[1], a[0][1]])
    if (
        P[here + 20000](
            [
                P[here + 10000]([a[0][0][0], a[0][0][1], v1]),
                P[here + 10000]([a[0][0][0], a[0][0][1], v2])
            ]
        )
    ):
        return 0
    else:
        return 1

T1771(P, here, a):
    v1 = P[here - 2890000]([a[0], a[2]])
    return P[here + 1]([a[1], v1[3]])

T1772(P, here, a):
    v1 = P[here + 10000]([0, a[10]])
    v2 = P[here + 40000]([a[4][0][0], v1])
    v3 = P[here + 50000]([(len(a[4][0][3]) * len(a[4][0][3])), 0])
    return [a[0], a[4], a[4][0][0], v2, v3, a[1], a[0][0][0]]

T1773(P, here, a):
    v1 = P[here + 10000]([a[0][2], len(a[0][3]), 1])
    v2 = (v1 - 1)
    return [a[0], a[1], v2, ((v2 mod a[1]) = 0)]

T1774(P, here, a):
    return P[here + 10000]([a[0], a[1], []])

T1775(P, here, a):
    if P[here - 220000]([a[0], a[1], a[2]]):
        return a[1]
    else:
        return concat(a[1], [a[2]])

T1776(P, here, a):
    if P[here - 200000]([a[0], a[2]]):
        if P[here - 190000]([[a[0][0], a[1]], a[2]]):
            return a[1]
        else:
            if P[here - 250000]([[a[0][0], a[0][1]], a[1], a[2]]):
                return a[1]
            else:
                return concat(a[1], [a[2]])
    else:
        return a[1]

T1777(P, here, a):
    v1 = P[here - 3090000]([a[0], a[2]])
    return P[here + 1]([a[1], v1[3]])

T1778(P, here, a):
    v1 = [a[0][0], a[0][4], a[0][4][0][0], len(a[0][4][0][3]), a[0][4][0][3]]
    v2 = P[here + 10000]([[a[0][0], a[0][4]], a[1]])
    v3 = P[here + 40022]([v1, a[0][6][1], v2, 24, a[0][6][0]])
    return [2, P[here + 50000]([0, v3[0]]), v3[1]]

T1779(P, here, a):
    v1 = P[here + 10000]([a[0][5][1], a[1]])
    v2 = P[here + 20000]([[a[0][0], a[0][4]], v1])
    v3 = P[here + 50000](len(a[0][4][0][3]))
    v4 = P[here + 60000]([a[0][4][0][0], v2, a[0][4][0][3], v3])
    return P[here + 80000](
        [
            a[0][4][0][0],
            len(a[0][4][0][3]),
            P[here + 70000]([a[0][4][0][0], len(a[0][4][0][3]), v4[1]])
        ]
    )

T1780(P, here, a):
    v1 = P[here - 3290000]([a[0], a[2]])
    return P[here + 1]([a[1], v1[3]])

T1781(P, here, a):
    return P[here + 10000]([a[0][1], P[here - 3540000]([a[0][0], a[1]])[3]])

T1782(P, here, a):
    v1 = P[here - 3810000]([a[0], a[2]])
    return P[here + 1]([a[1], v1[3]])

T1783(P, here, a):
    v1 = P[here - 3920001]([a[0], a[2]])
    return P[here + 25]([a[1], v1[3]])

T1784(P, here, a):
    v1 = P[here - 4330023]([a[0], a[2]])
    return P[here + 25]([a[1], v1[3]])

T1785(P, here, a):
    return P[here + 50000](P[here + 10000]([a[1], a[0]]))

T1786(P, here, a):
    return P[here + 10000]([a[1], a[0]])

T1787(P, here, a):
    v1 = P[here - 60000]([a[1][7], a[2][1]])
    v2 = P[here + 10000]([a[1], a[2][2]])
    if v2:
        return [1, v1, a[2][2], [a[1][2]]]
    else:
        v3 = P[here + 40000]([a[0], a[1][5], a[1][10], a[2][2], v1])
        if v3[0]:
            v4 = P[here - 1840000]([a[0], v3[1]])
            if (v4[0] = 2):
                return P[here + 30000]([a[0], a[1], v3[1]])
            else:
                return v4
        else:
            return v3

T1788(P, here, a):
    v1 = P[here - 1610000](a[0])
    return P[here - 410000]([v1, a[1]])

T1789(P, here, a):
    v1 = P[here - 1850000](a)
    return v1[1][0]

T1790(P, here, a):
    v1 = P[here - 10000](a[1])
    v2 = P[here - 10000](a[2])
    v3 = P[here - 50000]([v1, v2])
    v4 = P[here - 1290000]([a[1], [v3]])
    return P[here - 1200000]([a[0], v4, 72])

T1791(P, here, a):
    v1 = P[here - 200000](a)
    v2 = P[here - 140000]([v1, a[3]])
    if P[here - 440000]([v1, v2]):
        return [0, P[here - 390000]([v1, a[1], P[here - 310000](v2[1])])]
    else:
        return P[here - 210000]([v1, a, v2])
~~~
