# 子程序体 T355–T816

给定当前表 P、地址 here 和输入 a，按以下指令执行。下标到子程序体的对应关系见[目录](../procedures.md)。

~~~text
T355(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 82]([d, [x[0][0], x[0][1][x[1]]]])])

T356(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 83]([d, [x[0][0], x[0][1][x[1]]]])])

T357(P, here, a):
    d, x = a[0], a[1]
    v3 = [x[0], x[1], [x[2], P[here - 50]([d, x[2]])], P[here - 76]([d, x[1]])]
    return P[here + 8]([d, [v3, x[3]]])

T358(P, here, a):
    d, x = a[0], a[1]
    if len(x[1]):
        v3 = P[here - 4]([d, [x[0][2], x[1][1][1]]])
        v4 = P[here + 1]([d, [[x[0][0], v3], 0, [x[0][3]]]])
        v5 = P[here - 39]([d, [x[1][0], x[0][2][1]]])
        v6 = P[here + 16]([d, [[x[0][0], v5], v4]])
        if (v6 < len(v4)):
            v7 = P[here - 39]([d, [v5, P[here - 51]([d, v4[v6]])]])
            v8 = P[here + 19]([d, [[[x[0][0], v4], v3], v4, [x[0][3]]]])
            v9 = P[here - 59]([d, [x[0][1], [x[0][1], v8]]])
            return [v7, v9]
        else:
            return []
    else:
        return []

T359(P, here, a):
    d, x = a[0], a[1]
    return P[here + 8]([d, [[x[0], x[2][x[1]]], x[0][1], x[2]]])

T360(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 42]([d, [x[0][1], x[2]]])
    if P[here + 10]([d, [[x[0][0][0], v3], x[1]]]):
        return x[1]
    else:
        return concat(x[1], [v3])

T361(P, here, a):
    d, x = a[0], a[1]
    return primitive(1, [x[0][0], P[here - 43]([d, [x[0][1], P[here - 55]([d, x[1]])]])])

T362(P, here, a):
    d, x = a[0], a[1]
    return P[here - 67]([d, [x[1], P[here + 17]([d, [[x[0][0], x[2]], x[0][1]]])]])

T363(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 45]([d, [x[0][1], x[1]]])
    v4 = P[here + 10]([d, [[x[0][0][0], v3], x[0][0][1]]])
    return P[here - 45]([d, [v3, P[here - 57]([d, x[0][0][1][v4]])]])

T364(P, here, a):
    d, x = a[0], a[1]
    return P[here - 9]([d, [x[0][0], x[2], x[0][1][x[1]]]])

T365(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        return 1
    else:
        if P[here - 11]([d, [x[0][0], x[0][1][x[1]]]]):
            return 1
        else:
            return 0

T366(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 14]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T367(P, here, a):
    d, x = a[0], a[1]
    return P[here - 16]([d, [x[0][0], x[2], x[0][1][x[1]]]])

T368(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 18]([d, [x[0][0], x[0][1][x[1]]]])])

T369(P, here, a):
    d, x = a[0], a[1]
    if x[0]:
        return P[here + 105]([d, x])
    else:
        return P[here + 1]([d, x])

T370(P, here, a):
    d, x = a[0], a[1]
    v3 = [x[1][0], [x[1][1][0]]]
    if (len(x[3]) = len(x[4])):
        if P[here + 56]([d, [[v3, x[3], x[4]], x[3]]]):
            return [x[1][1][0], x[1]]
        else:
            return []
    else:
        return []

T371(P, here, a):
    d, x = a[0], a[1]
    v3 = (x[0] - 1)
    v4 = P[here + 61]([d, [[x[1], x[2]], v3, x[1]]])
    v5 = P[here + 4]([d, [v4, x[3]]])
    v6 = P[here + 4]([d, [v4, x[4]]])
    v7 = P[here + 46]([d, [v5, v6]])
    v8 = P[here + 64]([d, [[v3, x[1], v4, v7], v7]])
    v9 = P[here + 76]([d, [[v4, v8, 0], P[here + 82]([d, len(v5)])]])
    v10 = P[here + 76]([d, [[v4, v8, len(v5)], P[here + 82]([d, len(v6)])]])
    v11 = P[here - 2]([d, [v3, x[1], v4, v10, v9]])
    if len(v11):
        return P[here + 998]([d, [x[1], x[2], v4, x[3], x[4], v11[1], P[here + 19]([d, v11[0]])]])
    else:
        return []

T372(P, here, a):
    d, x = a[0], a[1]
    if is_number(P[here + 2]([d, [x[0][0], x[0][1], x[1]]])):
        return 0
    else:
        return 1

T373(P, here, a):
    d, x = a[0], a[1]
    return eq(
        len(P[here + 47]([d, [[x[0][0], x[1]], x[0][1]]])),
        len(P[here + 47]([d, [[x[0][0], x[1]], x[0][2]]]))
    )

T374(P, here, a):
    d, x = a[0], a[1]
    if (x[1][0] = x[2][0]):
        v3 = P[here + 16]([d, x[1][2]])
        v4 = P[here + 16]([d, x[2][2]])
        v5 = [x[1][1][0], P[here + 28]([d, [[v3, x[1][2]], x[1][1][1]]])]
        v6 = P[here + 12]([d, [v4, x[1][2]]])
        return primitive(14, [x[0], v5, v6])
    else:
        return 0

T375(P, here, a):
    d, x = a[0], a[1]
    return P[here + 54]([d, [x, len(x[1]), []]])

T376(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    v4 = [x[0][0], v3]
    if (P[here + 47]([d, [v4, x[0][1]]]) = x[1]):
        return concat(x[2], [P[here + 44]([d, [v4, x[0][1]]])])
    else:
        return x[2]

T377(P, here, a):
    d, x = a[0], a[1]
    v3 = primitive(8, x[2])
    return P[here + 35]([d, [x[2][0], P[here + 40]([d, [x[0][1][1], v3]])]])

T378(P, here, a):
    d, x = a[0], a[1]
    return P[here + 60]([d, [x, x[0][3]]])

T379(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 62]([d, [x, x[0][1]]])
    v4 = P[here + 77]([d, [0, v3, []]])
    return P[here + 80]([d, v4])

T380(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 6]([d, [x[0][0][0][1], x[0][1][0], x[1]]])
    if is_number(v3):
        return [x[0][0][0][1][1][0], []]
    else:
        v4 = P[here + 6](
            [d, [v3[0], P[here + 6]([d, [P[here + 10]([d, x[0][1][0][2]]), x[1][2]]])]]
        )
        v5 = P[here + 10]([d, v4])
        v6 = P[here + 25]([d, [x[0][0][0][1][0], v3[1]]])
        v7 = primitive(14, [x[0][0][0][2], v6, x[0][0][0][1][1][0]])
        v8 = P[here + 25]([d, [x[0][0][0][1][0], v7[1]]])
        v9 = P[here + 64]([d, [v5, x[0][0][1]]])
        if x[0][0][0][0]:
            v10 = P[here + 85]([d, [x[0][0][0][0], x[0][0][0][2], v6, v8, v9, x[0][1]]])
        else:
            v10 = P[here - 11]([d, [x[0][0][0][0], v6, v8, v9, x[0][1]]])
        return [v5, v10]

T381(P, here, a):
    d, x = a[0], a[1]
    return [x[1][0], x[1][1], P[here + 5]([d, [x[1][2], x[0]]])]

T382(P, here, a):
    d, x = a[0], a[1]
    v3 = (x[0][2] + x[1])
    v4 = P[here + 68]([d, [v3, x[0][1]]])
    v5 = x[0][1][v4][v4]
    v6 = P[here + 30]([d, [x[0][0][0], P[here + 35]([d, [x[0][0][1], v5[1][1]]])]])
    return [v4, v6, x[0][1][v4][v3][0]]

T383(P, here, a):
    d, x = a[0], a[1]
    if len(x[1][x[0]]):
        return 1
    else:
        return 0

T384(P, here, a):
    d, x = a[0], a[1]
    return P[here + 2]([d, [P[here + 2]([d, [x[0][0], x[1]]]), x[0][1]]])

T385(P, here, a):
    d, x = a[0], a[1]
    if len(x[2][1]):
        v3 = P[here + 1]([d, [x[2][0], x[2][1][0]]])
        if len(x[1]):
            v4 = P[here + 1]([d, [P[here + 5]([d, x[1][0]]), v3]])
            return [
                x[1][0],
                [x[1][1][0], P[here + 32]([d, [concat(x[1][1][1], [v4]), x[2][1][1][1]]])]
            ]
        else:
            return [v3, x[2][1][1]]
    else:
        return x[1]

T386(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 20]([d, [x[0][0], x[0][1][x[1]]]])])

T387(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 50]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T388(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 53]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T389(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        if P[here - 55]([d, [x[0][0], x[0][1][x[1]]]]):
            return 1
        else:
            return 0
    else:
        return 0

T390(P, here, a):
    d, x = a[0], a[1]
    return P[here - 55]([d, [x[0][0], x[1], x[2]]])

T391(P, here, a):
    d, x = a[0], a[1]
    return P[here - 57]([d, [x[0][0], x[1], x[2]]])

T392(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 59]([d, [x[0][0], x[0][1][x[1]]]])])

T393(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 61]([d, [x[0][0], x[0][1][x[1]]]])])

T394(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 63]([d, [x[0][0], x[0][1][x[1]]]])])

T395(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 65]([d, [x[0][0], x[0][1][x[1]]]])])

T396(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 67]([d, [x[0][0], x[0][1][x[1]]]])])

T397(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 69]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T398(P, here, a):
    d, x = a[0], a[1]
    return P[here - 73]([d, [x[0][0], x[2], x[0][1][x[1]]]])

T399(P, here, a):
    d, x = a[0], a[1]
    v3 = [x[1][0], [x[1][1][0]]]
    v4 = P[here - 90]([d, [v3, x[4]]])
    v5 = P[here - 90]([d, [v3, x[5]]])
    v6 = P[here - 48]([d, [v4, v5]])
    v7 = P[here - 53]([d, [x[1][0], P[here - 48]([d, [x[1][1], x[2][1]]])]])
    v8 = P[here + 3]([d, [[[v7, x[3], x[1], [0, x[5][0][1], x[5][0][2]], x[1][1][0]], v6], v6]])
    v9 = P[here - 18]([d, [[x[3], v8, 0], P[here - 12]([d, len(v4)])]])
    v10 = P[here - 18]([d, [[x[3], v8, len(v4)], P[here - 12]([d, len(v5)])]])
    return P[here - 96]([d, [x[0], x[2], x[3], v9, v10]])

T400(P, here, a):
    d, x = a[0], a[1]
    return P[here + 5]([d, [[x[0][0], x[1]], x[0][1]]])

T401(P, here, a):
    d, x = a[0], a[1]
    if (len(x[0][1]) = len(x[1])):
        if (x[0][1][0][0] = x[1][0][0]):
            return P[here + 902](
                [
                    d,
                    [
                        x[0][0][0],
                        x[0][0][1],
                        x[0][0][2],
                        [x[0][0][3], [1, x[0][1][0][1], x[0][1][0][2]]],
                        [x[0][0][3], [1, x[1][0][1], x[1][0][2]]],
                        x[0][0][0],
                        x[0][0][4]
                    ]
                ]
            )
        else:
            return []
    else:
        return []

T402(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 4]([d, [x[0][0], x[0][1][x[1]]]])])

T403(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 6]([d, [x[0][0], x[0][1][x[1]]]])])

T404(P, here, a):
    d, x = a[0], a[1]
    v3 = [x[1][0], [x[1][1][0]]]
    v4 = P[here - 99]([d, [v3, x[3]]])
    v5 = P[here - 99]([d, [v3, x[4]]])
    v6 = P[here - 57]([d, [v4, v5]])
    v7 = P[here - 39]([d, [[0, x[1], x[1], v6], v6]])
    v8 = P[here - 27]([d, [[x[2], v7, 0], P[here - 21]([d, len(v4)])]])
    v9 = P[here - 27]([d, [[x[2], v7, len(v4)], P[here - 21]([d, len(v5)])]])
    return P[here - 103]([d, [x[0], x[1], x[2], v8, v9]])

T405(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[4], x[3]]])
    v4 = P[here + 4]([d, v3])
    v5 = P[here + 25]([d, [0, len(x[4]), v4]])
    v6 = P[here + 25]([d, [len(x[4]), len(x[3]), v4]])
    v7 = P[here + 28]([d, x[2]])
    return P[here + 33]([d, [x[0], x[1], v7, v6, v5, x[5], x[6]]])

T406(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, x]])

T407(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 12]([d, x[1][1]])
    return [v3, v4, x[1][2]]

T408(P, here, a):
    d, x = a[0], a[1]
    if (x[0][0] = x[1][0]):
        return P[here + 1]([d, [x[0][1], x[1][1]]])
    else:
        return 0

T409(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    if v3:
        return P[here + 1]([d, [x[1], x[0]]])
    else:
        return 0

T410(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[1], x[0][1]]])

T411(P, here, a):
    d, x = a[0], a[1]
    return primitive(1, [x[0], x[1]])

T412(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, x[1], 0, []]])

T413(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [x[0][2][(x[0][0] + x[1])]])

T414(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[2], x[1], x[3], x[4]]])
    v4 = P[here + 347]([d, [x[2], x[1], x[3]]])
    v5 = P[here + 2779]([d, [x[5], x[6]]])
    v6 = P[here + 449]([d, [[x[2], x[1], v3[0][0], v3[4][1], v3[4][0]], v4[0], x[6]]])
    v7 = P[here + 2776]([d, [len(v3[4][0]), [0, []]]])
    v8 = P[here + 683]([d, [[x[2], x[1], v3[0][0], v3[4][1], v3[4][0]], v5[1], v7, v6]])
    if len(v8):
        v9 = P[here + 2772]([d, [x[6], v8[0]]])
        v10 = P[here + 2111]([d, [x[2], x[1], v3[0][0], v3[2], v4[0], v9]])
        v11 = P[here + 2426]([d, [[x[2], x[1], v3[0][0], v3[2]], v3[0][1], v8[1][1]]])
        return [v10, v11]
    else:
        return []

T415(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0], x[1], x[3]]])
    v4 = P[here + 103]([d, [x[1], x[0]]])
    v5 = P[here + 263]([d, ((x[0][0] * x[0][0]) + 1)])
    v6 = P[here + 263]([d, len(v4)])
    v7 = P[here + 199]([d, [[x[0], v4, v5, v6], v3[1]]])
    v8 = P[here + 263]([d, (len(v4) + len(v5))])
    v9 = [v8, v6, v7]
    v10 = P[here + 266]([d, v9])
    v11 = P[here + 294]([d, v9])
    return [v3, v4, v9, v10, v11]

T416(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 12]([d, [x[0], x[2]]])
    v4 = P[here + 1]([d, [[x[0], x[1]], v3]])
    return [v3, v4]

T417(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0][0], x[0][1], x[1], x[1]]])
    return v3[1]

T418(P, here, a):
    d, x = a[0], a[1]
    return P[here + 11]([d, [[[0, x[0], x[0], []], x[2]], x[3]]])

T419(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 66]([d, v3])
    return P[here + 69]([d, v4])

T420(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, (len(x[1][1]) - 1), 0, []]])

T421(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 1]([d, [x[0][0], x[0][1], x[1]]])])

T422(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    return P[here + 31]([d, v3])

T423(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 2]([d, x])
    v5 = P[here + 4]([d, [x[1][1][(x[2] + 1)], v3, x[1][1][0]]])
    v6 = P[here + 5]([d, [(len(x[1][1]) - 1), (len(x[0][1]) - 1), x[2]]])
    v7 = P[here + 6]([d, [v3, 0]])
    return [[v4, v5], v6, v7]

T424(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 1]([d, [x[0], x[1], (x[2] + 1)]])
    return P[here + 2]([d, [v3, v4]])

T425(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 6]([d, x[1][1]])
    v4 = P[here + 9]([d, [x[2], v3]])
    return [x[0][0], P[here + 12]([d, [x[0][1], v4]])]

T426(P, here, a):
    d, x = a[0], a[1]
    v3 = primitive(5, x[0])
    v4 = primitive(5, x[1])
    return (v4 div v3)

T427(P, here, a):
    d, x = a[0], a[1]
    if x[1]:
        v3 = P[here + 13]([d, [x[0], x[0]]])
        if (x[1] mod 2):
            v4 = P[here + 13]([d, [x[0], x[2]]])
        else:
            v4 = x[2]
        return P[here]([d, [v3, (x[1] div 2), v4]])
    else:
        return x[2]

T428(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 16]([d, [x[0], [0, []]]])
    v4 = P[here + 16]([d, [x[1], v3]])
    v5 = P[here + 19]([d, [x[0], x[2], v4]])
    return [v5, v3]

T429(P, here, a):
    d, x = a[0], a[1]
    return [(0 < x[1]), P[here + 1]([d, [(x[0] + x[1]), []]])]

T430(P, here, a):
    d, x = a[0], a[1]
    if x[0]:
        return P[here]([d, [(x[0] div 2), concat(x[1], [(x[0] mod 2)])]])
    else:
        return x[1]

T431(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, (len(x) - 1), 0, []]])

T432(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [x[0][(x[1] + 1)]])

T433(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 1]([d, [x[1], [0, [1]], x[0][0]]])])

T434(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [(if (x[0][0] = x[1]) then x[0][1] else [0, []])])

T435(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[0]])
    v4 = P[here + 2]([d, [x[1][0], v3[1], x[1][1]]])
    return [x[2], v4]

T436(P, here, a):
    d, x = a[0], a[1]
    return primitive(17, x)

T437(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, [x[0], x[1]]])
    if len(v3):
        return v3[(len(v3) - 1)]
    else:
        return x[2]

T438(P, here, a):
    d, x = a[0], a[1]
    if (x[2][0] = 0):
        return x[0][x[2][1]]
    else:
        if (x[2][0] = 1):
            return P[here + 25]([d, [[1, [1]], x[1][x[2][1]]]])
        else:
            return P[here + 22]([d, [x[1][x[2][1]], x[1][x[2][2]]]])

T439(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 3]([d, [x[0][0], x[2], x[0][1][x[1]]]])])

T440(P, here, a):
    d, x = a[0], a[1]
    if (x[1] < len(x[0])):
        v3 = P[here]([d, [x[0], (x[1] + 1)]])
        return ((v3 * 2) + x[0][x[1]])
    else:
        return 0

T441(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 2]([d, [x[1], 0]])
    if x[0]:
        return [0, v3]
    else:
        return [v3, 0]

T442(P, here, a):
    d, x = a[0], a[1]
    return [(0 < x[1]), P[here - 2]([d, [(x[0] + x[1]), []]])]

T443(P, here, a):
    d, x = a[0], a[1]
    return [(x[0] - x[1]), (x[1] - x[0])]

T444(P, here, a):
    d, x = a[0], a[1]
    return P[here - 1]([d, [(x[0][0] + x[1][0]), (x[0][1] + x[1][1])]])

T445(P, here, a):
    d, x = a[0], a[1]
    return P[here - 3](
        [
            d,
            [
                ((x[0][0] * x[1][0]) + (x[0][1] * x[1][1])),
                ((x[0][0] * x[1][1]) + (x[0][1] * x[1][0]))
            ]
        ]
    )

T446(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 9]([d, x[0]])
    v4 = P[here - 9]([d, x[1]])
    v5 = P[here - 6]([d, [v3, v4]])
    return P[here - 8]([d, v5])

T447(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 11]([d, x[0]])
    v4 = P[here - 11]([d, x[1]])
    v5 = P[here - 6]([d, [v3, v4]])
    return P[here - 10]([d, v5])

T448(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 9]([d, [x[0][0][x[1]], x[0][1][x[1]]]])])

T449(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 10]([d, [x[0][0], x[0][1][x[1]]]])])

T450(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, len(x), 0, [[], []]]])

T451(P, here, a):
    d, x = a[0], a[1]
    return [concat(x[2][0], [x[0][x[1]][0]]), concat(x[2][1], [x[0][x[1]][1]])]

T452(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[1], x[0][0][x[1]], len(x[0][0])]])
    return concat(x[2], [P[here + 4]([d, [v3, x[0][1][x[1]]]])])

T453(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 13]([d, [x[0][0][x[1]], x[0][1][x[1]]]])])

T454(P, here, a):
    d, x = a[0], a[1]
    return P[here - 2]([d, [(x[0][0] + x[1][1]), (x[0][1] + x[1][0])]])

T455(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 10]([d, x[0]])
    v4 = P[here - 10]([d, x[1]])
    v5 = P[here - 6]([d, [v3, v4]])
    return P[here - 9]([d, v5])

T456(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0][0], x[1][1]]])
    v4 = P[here + 46]([d, [x[0][2], x[0][3], v3]])
    return P[here + 58]([d, [x[0][1], v4]])

T457(P, here, a):
    d, x = a[0], a[1]
    v3 = (len(x[0][1]) - 1)
    v4 = P[here + 1]([d, [v3, 0, v3]])
    v5 = P[here + 11]([d, [x, v4, []]])
    return v5[1]

T458(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0], [0, []]]])
    v4 = P[here + 1]([d, [x[1], v3]])
    v5 = P[here + 4]([d, [x[0], x[2], v4]])
    return [v5, v3]

T459(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, [len(x[1]), [0, []]]])
    return P[here + 5]([d, [[x[2], v3], len(x[0])]])

T460(P, here, a):
    d, x = a[0], a[1]
    if (x[1] < len(x[0][0])):
        return x[0][0][x[1]]
    else:
        return x[0][1]

T461(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[1]])
    return P[here + 4]([d, [x[0], v3]])

T462(P, here, a):
    d, x = a[0], a[1]
    if (len(x[1]) * len(x[2])):
        return P[here + 1]([d, x])
    else:
        return [[], []]

T463(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    return P[here + 18]([d, [(len(x[0]) * len(x[2])), (len(x[1]) * len(x[2])), v3]])

T464(P, here, a):
    d, x = a[0], a[1]
    return P[here + 3]([d, [x, (len(x[0]) * len(x[2]))]])

T465(P, here, a):
    d, x = a[0], a[1]
    return P[here + 9]([d, [x, (len(x[0][1]) * len(x[0][2]))]])

T466(P, here, a):
    d, x = a[0], a[1]
    if ((x[0][1] mod len(x[0][0][2])) = (x[1] mod len(x[0][0][2]))):
        return at(
            x[0][0][2][(x[0][1] mod len(x[0][0][2]))][(x[0][1] div len(x[0][0][2]))],
            (x[1] div len(x[0][0][2]))
        )
    else:
        return [0, []]

T467(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 14]([d, [x[0][0], x[0][1][x[1]]]])])

T468(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 2]([d, [x[1], v3[1]]])
    v5 = P[here + 5]([d, [x[1], v4]])
    v6 = P[here + 6]([d, v5[1]])
    return [v6, v5[2]]

T469(P, here, a):
    d, x = a[0], a[1]
    return primitive(15, x)

T470(P, here, a):
    d, x = a[0], a[1]
    return primitive(16, x)

T471(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, len(x), 0, []]])

T472(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [x[0][x[1]][x[1]]])

T473(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    return P[here + 42]([d, [((len(x[0]) * len(x[2])) + len(x[1])), (len(x[1]) * len(x[2])), v3]])

T474(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 38]([d, (len(x[1]) * len(x[2]))])
    v5 = P[here + 18]([d, [x[1], v4, len(x[2])]])
    return P[here + 35]([d, [v3, v5]])

T475(P, here, a):
    d, x = a[0], a[1]
    return P[here + 2]([d, [x, len(x[0])]])

T476(P, here, a):
    d, x = a[0], a[1]
    return P[here + 8]([d, [x, len(x[0][1])]])

T477(P, here, a):
    d, x = a[0], a[1]
    if (x[0][1] = (x[1] div x[0][0][2])):
        return [0, [1]]
    else:
        return [0, []]

T478(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0][0], x[0][1], x[0][2], x[1], x[2]]])
    v4 = P[here + 185]([d, [len(x[0][4]), v3, x[0][3]]])
    return P[here + 213]([d, [v4, x[0][4]]])

T479(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[4], x[3]]])
    return P[here + 4]([d, [x[0], x[1], x[2], v3]])

T480(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 82]([d, [x[0][0], x[0][1][x[1]]]])])

T481(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[2], x[3]]])
    v4 = P[here + 4]([d, [x[0], x[1], v3]])
    v5 = P[here + 102]([d, [0, len(x[2]), v4]])
    v6 = P[here + 105]([d, [[len(x[2]), len(x[3])], v5]])
    v7 = P[here + 119]([d, [x[0], v6]])
    v8 = P[here + 173]([d, len(x[2])])
    v9 = P[here + 173]([d, (len(x[0][1]) - 1)])
    return P[here + 164]([d, [v8, v9, v7]])

T482(P, here, a):
    d, x = a[0], a[1]
    return P[here + 68]([d, [[0, x[0], x[0], x[2]], x[2]]])

T483(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0][0], x[0][1], x[1]]])

T484(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    return P[here + 4]([d, v3])

T485(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    return v3[0]

T486(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, [[], x]])
    return x[v3]

T487(P, here, a):
    d, x = a[0], a[1]
    return (0 < len(x[1]))

T488(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 3]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T489(P, here, a):
    d, x = a[0], a[1]
    return P[here + 2]([d, [x, (len(x[1]) * len(x[0]))]])

T490(P, here, a):
    d, x = a[0], a[1]
    return x[0][2][(x[1] mod len(x[0][0]))][(x[1] div len(x[0][0]))]

T491(P, here, a):
    d, x = a[0], a[1]
    return concat(
        x[2],
        [
            (let v3 =
                P[here + 1]([d, [x[1], x[0][2]]])
             in
                P[here + 5]([d, [x[0][1], v3, [0, []]]])
            )
        ]
    )

T492(P, here, a):
    d, x = a[0], a[1]
    return x[1][x[0]]

T493(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, len(x[0]), 0, x[2]]])

T494(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 14]([d, [x[0][0][x[1]], x[0][1][x[1]]]])
    return P[here + 12]([d, [x[2], v3]])

T495(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 16]([d, [x[0][0][x[1]], x[0][1][x[1]]]])])

T496(P, here, a):
    d, x = a[0], a[1]
    if (x[1][0] + x[1][1]):
        if x[0][1]:
            return [(((x[1][0] + x[1][1]) - 1) - ((x[0][1] - 1) mod (x[1][0] + x[1][1]))), 0]
        else:
            return [(x[0][0] mod (x[1][0] + x[1][1])), 0]
    else:
        return x[0]

T497(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 13]([d, x[0]])
    v4 = P[here - 13]([d, x[1]])
    v5 = P[here - 6]([d, [v3, v4]])
    return P[here - 12]([d, v5])

T498(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [1, (len(x[1][1]) - 1), x[1][1]]])
    v4 = P[here + 4]([d, [x[0], v3]])
    return P[here + 417]([d, [x[1], x[0][4], v4, x[2], x[3]]])

T499(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 398]([d, x[1]])
    v5 = P[here + 1]([d, [x[0], v4]])
    return [v3[0], v3[1], v5[0], v5[1]]

T500(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 8]([d, [len(x[0][4]), [0, []]]])
    v4 = P[here + 51]([d, [x[0], x[1], v3]])
    v5 = P[here + 5]([d, len(x[0][4])])
    v6 = P[here + 2]([d, [[x[0], x[1], v4, len(x[0][4])], v5]])
    v7 = P[here + 39]([d, [len(x[0][4]), v6]])
    return [v7, v4]

T501(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 10]([d, [x[1], [0, [1]], x[0][3]]])
    v4 = P[here + 50]([d, [x[0][0], x[0][1], v3]])
    return P[here + 13]([d, [x[0][0][4], v4, x[0][2]]])

T502(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[1], x[2]]])
    return P[here + 4]([d, [v3, x[0]]])

T503(P, here, a):
    d, x = a[0], a[1]
    return P[here + 2]([d, [x[1], P[here + 5]([d, x[0]])]])

T504(P, here, a):
    d, x = a[0], a[1]
    return P[here + 7]([d, [x[1], x[0]]])

T505(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [len(x[0][4]), x[0][3], x[2]]])
    v4 = P[here + 61]([d, [x[0][0], x[0][2], v3]])
    v5 = P[here + 102]([d, x[1]])
    v6 = P[here + 114]([d, [v5, v4]])
    v7 = P[here + 117]([d, [x[0][0], x[0][1], x[0][2], v6]])
    v8 = P[here + 297]([d, [len(x[0][4]), v7, x[0][3]]])
    return P[here + 325]([d, [v8, x[0][4]]])

T506(P, here, a):
    d, x = a[0], a[1]
    if x[0]:
        return P[here + 1]([d, x])
    else:
        return []

T507(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [[x[0], x[0], x[1]], x[2]]])
    return v3[1]

T508(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[0]])
    return P[here + 2]([d, [x[0][0], v3[0], v3[1], x[1]]])

T509(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [len(x[3]), x[2]]])
    v4 = P[here + 4]([d, [v3, x[3]]])
    return P[here + 23]([d, [x[0], x[1], v4]])

T510(P, here, a):
    d, x = a[0], a[1]
    if len(x[1]):
        v3 = P[here + 1]([d, [x[1][0], x[0][0][0]]])
        if is_number(v3):
            return 0
        else:
            v4 = P[here + 5]([d, x[0]])
            v5 = P[here + 2]([d, x[1]])
            v6 = P[here + 2]([d, x[0][0]])
            v7 = P[here + 10]([d, [v3[1], v6]])
            v8 = P[here + 13]([d, [v5, v7]])
            v9 = P[here]([d, [v4, v8]])
            if is_number(v9):
                return 0
            else:
                return [1, P[here + 16]([d, [[v3[1]], v9[1]]])]
    else:
        return [1, []]

T511(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 48]([d, x])
    if len(v3[1]):
        return 0
    else:
        return [1, P[here + 47]([d, x])]

T512(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 3]([d, x])
    return P[here + 1]([d, [[], v3]])

T513(P, here, a):
    d, x = a[0], a[1]
    return P[here - 7]([d, x[1]])

T514(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 35]([d, [x[0][0], x[0][1][x[1]]]])])

T515(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 31]([d, [x[0][0][x[1]], x[0][1][x[1]]]])])

T516(P, here, a):
    d, x = a[0], a[1]
    if is_number(x[2]):
        return 0
    else:
        v3 = P[here + 1]([d, [x[0], x[2][1]]])
        return [1, P[here + 5]([d, [x[0], v3, x[1]]])]

T517(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [(x[0] - len(x[1])), [0, []]]])
    return P[here - 4]([d, [x[1], v3]])

T518(P, here, a):
    d, x = a[0], a[1]
    if (x[1][0] + x[1][1]):
        if x[0][1]:
            if x[1][1]:
                return [(((x[0][1] - 1) div (x[1][0] + x[1][1])) + 1), 0]
            else:
                return [0, (((x[0][1] - 1) div (x[1][0] + x[1][1])) + 1)]
        else:
            if x[1][1]:
                return [0, (x[0][0] div (x[1][0] + x[1][1]))]
            else:
                return [(x[0][0] div (x[1][0] + x[1][1])), 0]
    else:
        return [0, 0]

T519(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 12]([d, x[0]])
    v4 = P[here - 12]([d, x[1]])
    v5 = P[here - 6]([d, [v3, v4]])
    return P[here - 11]([d, v5])

T520(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 38]([d, len(x[1])])
    return P[here + 1]([d, [x, v3]])

T521(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0][0], len(x[0][1]), x[1], x[0][2], x[0][1][x[1]]]])

T522(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[1], (len(x[0][1]) - 1), x[2], x[3]]])
    v4 = P[here + 10]([d, [x[0], v3]])
    return P[here + 132]([d, [v4, x[4]]])

T523(P, here, a):
    d, x = a[0], a[1]
    return P[here + 2]([d, [x, x[1]]])

T524(P, here, a):
    d, x = a[0], a[1]
    return x[0][3][(x[0][2] + (x[0][0] * x[1]))]

T525(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, len(x[1]), 0, x[0][1][0]]])

T526(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0][0][1][(x[1] + 1)], x[0][1][x[1]], x[2]]])

T527(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[1]])
    if v3[1]:
        v4 = P[here + 8]([d, x[0]])
    else:
        v4 = x[0]
    return P[here + 3]([d, [v4, (v3[0] + v3[1]), x[2]]])

T528(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[1], 0]])
    if x[0]:
        return [0, v3]
    else:
        return [v3, 0]

T529(P, here, a):
    d, x = a[0], a[1]
    if x[1]:
        v3 = P[here + 1]([d, [x[0], x[0]]])
        if (x[1] mod 2):
            v4 = P[here + 1]([d, [x[0], x[2]]])
        else:
            v4 = x[2]
        return P[here]([d, [v3, (x[1] div 2), v4]])
    else:
        return x[2]

T530(P, here, a):
    d, x = a[0], a[1]
    if (1 < x[0][0]):
        if (1 < len(x[0][1])):
            return P[here + 1]([d, x])
        else:
            return P[here + 2]([d, x])
    else:
        return P[here + 2]([d, x])

T531(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1009]([d, x])
    v4 = P[here + 243]([d, v3])
    if len(v4):
        return P[here + 978]([d, [v4[0][0], v4[2]]])
    else:
        return []

T532(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 126]([d, [x[1], x[3], x[4]]])
    v4 = P[here + 151]([d, v3])
    if v4:
        return [x[0][1][0], [x[0][0], [x[0][1][0]]]]
    else:
        return []

T533(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [[x[1], x[4]], x[2]]])
    v4 = P[here + 65]([d, [v3[0], [v3[0][0], v3[0][2], v3[0][1]]]])
    return [x[0], v3, v4]

T534(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0][0], x[1][0], x[1][1], x[0][1]]])
    v4 = P[here + 54]([d, [x[1][0], v3]])
    v5 = P[here + 1]([d, [x[0][0], x[1][2], x[1][3], x[0][1]]])
    v6 = P[here + 54]([d, [x[1][2], v5]])
    return [concat(x[0][0], [[0, []]]), v4, v6]

T535(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[3], x[1]]])
    v4 = P[here + 26]([d, [v3, x[2]]])
    v5 = P[here + 29]([d, [v4, x[3]]])
    return P[here + 32]([d, [v5, x[0]]])

T536(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0], x[1], [0, []]]])

T537(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 11]([d, [x[0][0][x[1]], x[0][1][x[1]]]])])

T538(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 4]([d, [len(x[1]), [0, []]]])
    return concat(v3, [concat(v4, [[0, [1]]])])

T539(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [concat(x[0][0][x[1]], [x[0][1][x[1]]])])

T540(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, [x[0][0], x[0][1], x[1][1]]])
    v4 = P[here + 2]([d, [x[0][0], x[1][2], x[0][2]]])
    return [x[0][0], v3, v4]

T541(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [[len(x[0]), x[2]], x[1]]])
    return P[here + 33]([d, [x[0], v3]])

T542(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0][0], x[1], x[0][1]]])

T543(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 1]([d, [x[0][0][x[1]], x[0][1][x[1]]]])])

T544(P, here, a):
    d, x = a[0], a[1]
    return P[here + 16]([d, [x[1], x[0]]])

T545(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [[], x]])

T546(P, here, a):
    d, x = a[0], a[1]
    return (len(x[1][1]) = 0)

T547(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 71]([d, [x[0][0][0], x[1]]])
    return [v4, v3, x[0][2]]

T548(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0][0], x[1]]])
    return P[here + 2]([d, [x[0][1], v3[1], x[0][2]]])

T549(P, here, a):
    d, x = a[0], a[1]
    if (x[2][0] = 0):
        return x[0][x[2][1]]
    else:
        if (x[2][0] = 1):
            return P[here + 5]([d, x[1][x[2][1]]])
        else:
            return P[here + 4]([d, [x[1][x[2][1]], x[1][x[2][2]]]])

T550(P, here, a):
    d, x = a[0], a[1]
    return [x[0], x[2], x[1]]

T551(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, x[0][0][0], 0, [x[0], x[1], x[2]]]])

T552(P, here, a):
    d, x = a[0], a[1]
    if len(x[2]):
        if P[here + 1]([d, (x[1] + 1)]):
            return P[here + 9]([d, [x[2][0], x[2][1], x[2][2], (x[1] + 1), x[0][3]]])
        else:
            return x[2]
    else:
        return []

T553(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    if (1 < x):
        return P[here + 4]([d, [x, v3]])
    else:
        return 0

T554(P, here, a):
    d, x = a[0], a[1]
    if (x[1] < 2):
        return 1
    else:
        return (0 < (x[0] mod x[1]))

T555(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0], x[1], x[0][0][1][0], x[3], x[4]]])
    v4 = P[here + 88]([d, v3])
    if len(v4):
        v5 = P[here + 525]([d, v4[0][0][1]])
        v6 = P[here + 528]([d, [x[0], v4[2]]])
        v7 = P[here + 595]([d, [v6, x[1]]])
        v8 = P[here + 642]([d, [x[0], v5]])
        v9 = P[here + 720]([d, [v4[2], x[2]]])
        return [v8, v7, v9]
    else:
        return []

T556(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[3], x[4]]])
    v4 = concat(v3[1], [[0, []]])
    v5 = P[here + 36]([d, [v4, x[0]]])
    v6 = P[here + 66]([d, [x[1], v4]])
    return [v5, v6, x[2], x[3], v3[0]]

T557(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    return P[here + 30]([d, v3])

T558(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 23]([d, [x[0], v3]])
    v5 = P[here + 5]([d, [v4, 0]])
    return [v3, v5]

T559(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 3]([d, x[1]])
    return P[here + 19]([d, [x[0], v3[0], len(x[1][1])]])[0]

T560(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, x[2], 0, [0, x[1]]]])

T561(P, here, a):
    d, x = a[0], a[1]
    if ((x[2][1] mod x[0][0]) = 0):
        return [(x[2][0] + 1), (x[2][1] div x[0][0])]
    else:
        return x[2]

T562(P, here, a):
    d, x = a[0], a[1]
    return (x[2] * x[0][0])

T563(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [0, x]])
    v4 = P[here + 1]([d, [1, x]])
    return [v3, v4]

T564(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0], x[1][1]]])
    v4 = P[here + 4]([d, [x[0], x[1][2]]])
    return [x[1][0], v3, v4]

T565(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0], x[1][1]]])
    v4 = P[here + 1]([d, [x[0], x[1][2]]])
    return [x[0], v3, v4]

T566(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, P[here + 3]([d, x[4]]), 0, [x[0], x[1], x[2]]]])

T567(P, here, a):
    d, x = a[0], a[1]
    if len(x[2]):
        return P[here + 6]([d, [x[2][0], x[2][1], x[2][2], x[0][3], x[0][4], x[1]]])
    else:
        return []

T568(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [len(x[4]), 0]])
    v4 = P[here + 4]([d, [[x[0][0], x[3], x[4], x[5], x[0][1], x[1]], v3]])
    if len(v4):
        v5 = P[here + 233]([d, [x[0], v4[0]]])
        v6 = P[here + 300]([d, [v5, x[1]]])
        v7 = P[here + 347]([d, [x[0], v4[1]]])
        v8 = P[here + 425]([d, [v4[0], x[2]]])
        return [v7, v6, v8]
    else:
        return []

T569(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[0]])
    return P[here + 117]([d, [v3, x[1]]])

T570(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[1], x[3]]])
    v4 = P[here + 4]([d, [[x[1], x[2], x[3], v3], x[4]]])
    v5 = P[here + 84]([d, [0, v4]])
    v6 = P[here + 84]([d, [1, v4]])
    v7 = P[here + 88]([d, [x[1], v3, x[5], x[2]]])
    return [x[0], x[1], v5, v6, v7]

T571(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[1], x[0][0], x[0][1], x[0][2]]])
    v4 = P[here + 44]([d, [x[1], x[0][0], x[0][3], x[0][1]]])
    return [v3, v4]

T572(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[1], x[0][1]]])
    return P[here + 26]([d, [v3, x[2], x[3]]])

T573(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 3]([d, x[1]])
    return ((((v3[0] mod x[0]) + x[0]) - (v3[1] mod x[0])) mod x[0])

T574(P, here, a):
    d, x = a[0], a[1]
    return P[here + 3]([d, [x, len(x[1])]])

T575(P, here, a):
    d, x = a[0], a[1]
    return P[here + 9]([d, [[x[0][0], x[0][1], x[0][2], x[1]], len(x[0][1])]])

T576(P, here, a):
    d, x = a[0], a[1]
    if (x[0][2] < x[0][1][x[0][3]]):
        if (x[0][2] < x[0][1][x[1]]):
            return x[0][0][x[0][3]][x[1]]
        else:
            return 0
    else:
        return (x[0][3] = x[1])

T577(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [len(x[3]), x[0][1]]])
    return P[here + 5]([d, [x[1], x[2], v3, x[3]]])

T578(P, here, a):
    d, x = a[0], a[1]
    return P[here + 2]([d, [x, len(x[3])]])

T579(P, here, a):
    d, x = a[0], a[1]
    return P[here + 8]([d, [x[0][0], x[0][1], x[0][2][x[1]]]])

T580(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 3]([d, x[2]])
    return ((v3[0] div x[1]) mod x[0])

T581(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[0]])
    return P[here + 16]([d, [v3, concat(x[1], [1])]])

T582(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, len(x[2])])
    v4 = P[here + 5]([d, [x, v3]])
    return [x[0], x[1], v4, concat(x[4], [1])]

T583(P, here, a):
    d, x = a[0], a[1]
    return P[here + 7]([d, [x[0][2][x[1]], x[0][3][x[1]]]])

T584(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 4]([d, [len(x[1]), 0]])
    return concat(v3, [concat(v4, [1])])

T585(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 73]([d, [x[0][0][0], v3]])
    if len(v4):
        return [v4[0], primitive(18, [x[0][0], x[0][1], x[0][2], x[1]])]
    else:
        return []

T586(P, here, a):
    d, x = a[0], a[1]
    return primitive(18, P[here + 1]([d, x]))

T587(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[0][0][1]])
    v4 = P[here + 4]([d, [x[0][0][1][0], v3]])
    v5 = P[here + 32]([d, [(x[0][0][0] + x[0][0][0]), v4]])
    v6 = P[here + 39]([d, [x[0][2], len(x[0][3])]])
    v7 = P[here + 68]([d, [x[0][3], x[1]]])
    return [v5, x[0][1], v6, v7]

T588(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 3]([d, x])
    v4 = P[here + 6]([d, x])
    v5 = P[here + 17]([d, len(x[0])])
    v6 = P[here + 25]([d, [v3, v4]])
    return concat(v6, [v5])

T589(P, here, a):
    d, x = a[0], a[1]
    return P[here + 8]([d, [x[1], x[0]]])

T590(P, here, a):
    d, x = a[0], a[1]
    return P[here + 7]([d, [x[0], x[1]]])

T591(P, here, a):
    d, x = a[0], a[1]
    v3 = len(x[0])
    v4 = P[here + 2]([d, [v3, x[1]]])
    return P[here + 5]([d, [x[0], v4]])

T592(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, (x + x)])
    return P[here + 5]([d, [x, v3]])

T593(P, here, a):
    d, x = a[0], a[1]
    if (x[1] < x[0]):
        return (x[0] + x[1])
    else:
        return (x[1] - x[0])

T594(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, [0, x[0]]])
    v4 = P[here + 2]([d, [1, x[0]]])
    v5 = P[here + 22]([d, x[1]])
    v6 = P[here + 5]([d, [v5, 2]])
    v7 = P[here + 26]([d, [v3, v4]])
    return concat(v7, [v6])

T595(P, here, a):
    d, x = a[0], a[1]
    return P[here + 3]([d, [x, (len(x[0]) + len(x[0]))]])

T596(P, here, a):
    d, x = a[0], a[1]
    return P[here + 9]([d, [[x[0][0], x[0][1], x[1]], (len(x[0][0]) + len(x[0][0]))]])

T597(P, here, a):
    d, x = a[0], a[1]
    if (x[0][1] < 2):
        if ((x[0][2] < len(x[0][0])) = (x[1] < len(x[0][0]))):
            if ((x[0][2] < len(x[0][0])) = (x[0][1] = 0)):
                return x[0][0][(x[0][2] mod len(x[0][0]))][(x[1] mod len(x[0][0]))]
            else:
                return ((x[0][2] mod len(x[0][0])) = (x[1] mod len(x[0][0])))
        else:
            return 0
    else:
        if ((x[0][2] < len(x[0][0])) = (x[1] < len(x[0][0]))):
            return 0
        else:
            return ((x[0][2] mod len(x[0][0])) = (x[1] mod len(x[0][0])))

T598(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x, 0]])
    return P[here + 1]([d, [x, v3]])

T599(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [(x[0] + x[0]), x[1]]])
    return P[here + 8]([d, [x[0], v3]])

T600(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, [x[0], x[1][1]]])
    if len(v3):
        return [P[here + 6]([d, [x[0], v3[0]]])]
    else:
        return []

T601(P, here, a):
    d, x = a[0], a[1]
    return ((x[1][0] < x[0]) = 0)

T602(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    if (v3 < len(x[1])):
        return [x[1][v3]]
    else:
        return []

T603(P, here, a):
    d, x = a[0], a[1]
    if (x[2] < x[1]):
        return x[2]
    else:
        if P[here - 4]([d, [x[0][0], x[0][1][x[1]]]]):
            return x[1]
        else:
            return (x[1] + 1)

T604(P, here, a):
    d, x = a[0], a[1]
    return P[here + 2]([d, [x, x[0]]])

T605(P, here, a):
    d, x = a[0], a[1]
    return (x[0][1][x[1]] - x[0][0])

T606(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[1], x[0][1]]])
    return P[here + 26]([d, [v3, x[0][0]]])

T607(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[1]])
    v4 = P[here + 13]([d, x[0][1]])
    v5 = P[here + 16]([d, [[v3, x[1]], v4]])
    v6 = P[here + 24]([d, [x[0][0], v5]])
    return [x[1], v6]

T608(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0][0], x[1]]])
    return P[here + 1]([d, [v3, x[0][1]]])

T609(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 1007]([d, x])
    v4 = P[here - 882]([d, [x[1], x[3], x[4]]])
    v5 = P[here - 852]([d, x[0]])
    v6 = P[here - 847]([d, v5[1]])
    v7 = P[here - 844]([d, [v3, v6]])
    return [v7, concat(v4, [[0, [1]]]), x[0][1][0], x[1]]

T610(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0], x[1], x[2], x[4], x[5]]])
    v4 = P[here + 181]([d, [x[0], x[3], v3]])
    if is_number(v4):
        return 0
    else:
        return P[here + 311]([d, [x[5], v4[1]]])

T611(P, here, a):
    d, x = a[0], a[1]
    if len(x[2]):
        return P[here + 1]([d, x])
    else:
        return [1, x[0][1][0]]

T612(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[1]])
    v4 = P[here + 42]([d, [[1, [1]], x[2]]])
    v5 = P[here + 45]([d, [[len(v3), len(x[2]), v3], v4]])
    if is_number(v5):
        return 0
    else:
        v6 = P[here + 103]([d, [(len(x[1][0]) * len(x[1][2])), len(x[1][1]), v5[1]]])
        v7 = P[here + 106]([d, [x[0], v6]])
        return [1, v7]

T613(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 54]([d, [x[0][0], x[0][1][x[1]]]])])

T614(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0], x[2]]])
    v4 = P[here + 320]([d, [x[0][0], x[1]]])
    return P[here + 330]([d, [x[0][0][0], v3, v4]])

T615(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, concat(x[0], [x[1]])])

T616(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0], x[1], x[2], x[4]]])
    v4 = P[here + 181]([d, [x[0], x[3], v3]])
    if is_number(v4):
        return 0
    else:
        return P[here + 311]([d, [x[4], v4[1]]])

T617(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[3], x[2]]])
    return P[here + 4]([d, [x[0], x[1], x[2], v3]])

T618(P, here, a):
    d, x = a[0], a[1]
    v3 = primitive(14, [x[2], x[0][1][x[1]], x[0][0][1][0]])
    return P[here + 1]([d, [x[0][0][0], v3[1]]])

T619(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[1], x[2][1]]])
    v4 = P[here + 4]([d, [x[0], v3]])
    return P[here + 11]([d, v4])

T620(P, here, a):
    d, x = a[0], a[1]
    if len(x[2]):
        return P[here + 1]([d, x])
    else:
        return []

T621(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[2][1][0], x[0][0][3][1]]])
    v4 = P[here + 1]([d, [x[2][1][0], x[0][0][3][2]]])
    v5 = P[here + 8]([d, [[x[0][0][0][0], x[0][0][1][0]], x[0][0][1][1], x[0][0][2][0]]])
    v6 = P[here + 9]([d, [[v5, x[0][0][2]], x[2][0]]])
    v7 = P[here + 118]([d, [x[0][1], x[0][0][1][0]]])
    v8 = P[here + 122]([d, [v3, x[0][2], x[0][0][1][0], v6]])
    v9 = P[here + 157]([d, [v3, x[2]]])
    v10 = P[here + 151]([d, [x[0][1], x[0][0][1][0]]])
    v11 = P[here + 350](
        [d, [[v4, v3, v10], [v3, x[0][2], x[0][0][1][0], v7], [v5, x[0][0][2]], v9]]
    )
    v12 = P[here + 313]([d, [v11, v3, v7, v8]])
    return P[here + 434]([d, [v3, x[2][0], v9, v11, v12[0], v12[1]]])

T622(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 69]([d, [x[0], x[1]]])
    v4 = P[here + 3]([d, [x[2], v3]])
    return P[here + 22]([d, [[x[0][0], len(x[2])], v4]])

T623(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 50]([d, [x[0][0], x[1]]])
    return P[here + 6]([d, [[v3, v3], x[0][1]]])

T624(P, here, a):
    d, x = a[0], a[1]
    return [x[1][0], P[here + 8]([d, x])]

T625(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x[0][0]])
    v4 = P[here + 1]([d, x[0][1]])
    v5 = P[here + 25]([d, [v4, x[1]]])
    return [x[0][0], P[here + 4]([d, x]), P[here + 4]([d, [x[0], v5]]), [x[0][0], [v3, v4]]]

T626(P, here, a):
    d, x = a[0], a[1]
    return P[here + 14]([d, [(x[0][0] + x[0][1]), P[here + 1]([d, [x[0][0], x[1]]])]])

T627(P, here, a):
    d, x = a[0], a[1]
    v3 = primitive(3, [x[0][1], x[0][2], P[here + 1]([d, [x[0][3][1][0], x[1], x[0][0]]])])
    return P[here + 9]([d, [x[0][3], v3[0]]])[0]

T628(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [[x[0][0], x[1], (2 * x[0][1]), x[0][1]], 0]])
    return concat(x[2], [[v3, x[0][0][(x[1] + ((2 * x[0][1]) * v3))][0]]])

T629(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 1]([d, [[x[0][0], x[0][1], x[0][2], x[1]], x[0][3][x[1]]]])])

T630(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, x[0][2], 0, []]])

T631(P, here, a):
    d, x = a[0], a[1]
    if len(x[2]):
        return x[2]
    else:
        return P[here + 1]([d, [x[0], x[1]]])

T632(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0][0][0], x[0][0][1][((x[1] * x[0][0][2]) + x[0][0][3])], x[0][1]]])
    if len(v3):
        return [x[1], v3[0]]
    else:
        return []

T633(P, here, a):
    d, x = a[0], a[1]
    if len(x[1]):
        return P[here + 1]([d, x])
    else:
        return []

T634(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, [P[here + 6]([d, x[1][0]]), x[2]]])
    v4 = [x[1][1][0], P[here + 18]([d, [x[1][1][1], x[0][1]]])]
    if primitive(1, [v4, v3]):
        return P[here + 1]([d, [x[1][1], x[0], [v3, x[2]]]])
    else:
        return []

T635(P, here, a):
    d, x = a[0], a[1]
    v3 = primitive(3, [x[0], x[1], x[2][0]])
    return [
        P[here + 1](
            [
                d,
                [
                    P[here + 1]([d, [x[2][1], P[here + 5]([d, v3[1]])]]),
                    P[here + 5]([d, x[2][1]])
                ]
            ]
        )
    ]

T636(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[2], x[0][0][(x[1] + ((2 * x[0][1]) * x[1]))][1][1]]])

T637(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, x[1][0]])
    return P[here + 1429]([d, P[here + 18]([d, [[x[1][0], v3], x[1][1][1]]])])

T638(P, here, a):
    d, x = a[0], a[1]
    return P[here + 13]([d, [P[here + 13]([d, [x[0][0], x[1]]]), x[0][1]]])

T639(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[0], x[1], P[here + 4]([d, [x[0], x[0][1][0]]])]])

T640(P, here, a):
    d, x = a[0], a[1]
    return P[here + 43]([d, [x[2], P[here + 1]([d, [x[0][0], x[0][1][x[1]]]])]])

T641(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 55]([d, [x[0][0][x[1]], x[0][1][x[1]]]])])

T642(P, here, a):
    d, x = a[0], a[1]
    return P[here + 9](
        [
            d,
            [
                0,
                P[here + 13](
                    [
                        d,
                        [
                            x[0][3],
                            P[here + 1](
                                [
                                    d,
                                    [
                                        x[0][0],
                                        P[here - 81]([d, [[x[0][0], x[0][2]], [x[1]]]])
                                    ]
                                ]
                            )
                        ]
                    ]
                )
            ]
        ]
    )

T643(P, here, a):
    d, x = a[0], a[1]
    return P[here + 13]([d, [x[0], P[here + 10]([d, P[here + 3]([d, [x[1], x[0][1]]])])]])

T644(P, here, a):
    d, x = a[0], a[1]
    return P[here + 5]([d, [P[here + 5]([d, [x[0][0], x[1]]]), x[0][1]]])

T645(P, here, a):
    d, x = a[0], a[1]
    return P[here - 27](
        [
            d,
            [
                x[0][3],
                P[here - 39](
                    [
                        d,
                        [
                            x[0][0],
                            P[here - 121](
                                [
                                    d,
                                    [
                                        [
                                            x[0][0],
                                            P[here - 121]([d, [[x[0][0], x[0][2]], x[1]]])
                                        ],
                                        x[0][1]
                                    ]
                                ]
                            )
                        ]
                    ]
                )
            ]
        ]
    )

T646(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 98]([d, [x[0][0], x[0][1][x[1]]]])])

T647(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][0]
    if (len(v3[3]) - v3[0]):
        return P[here + 2]([d, x])
    else:
        return P[here + 1]([d, x])

T648(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 3]([d, [[x[1], x[0][0]], x[3]]])
    v4 = P[here + 3]([d, [[x[1], x[0][0]], x[2]]])
    return [v3, v4]

T649(P, here, a):
    d, x = a[0], a[1]
    v3 = [x[0][0][0], x[0][0][1], x[0][0][2], P[here + 32]([d, x[0][0][3]])]
    v4 = P[here + 1]([d, [[x[1], v3], x[3]]])
    v5 = P[here + 1]([d, [[x[1], v3], x[2]]])
    return [v4, v5]

T650(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 7]([d, x[1]])
    return P[here + 28]([d, [[[0, (if v4 then [1] else [])]], v3]])

T651(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [[], x[1]]])
    return P[here + 5]([d, [x[0], v3]])

T652(P, here, a):
    d, x = a[0], a[1]
    return x[1][1]

T653(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 112]([d, [x[0][0], x[1]]])
    return P[here - 63]([d, [x[0][1], v3]])

T654(P, here, a):
    d, x = a[0], a[1]
    return P[here + 5]([d, P[here + 1]([d, [[], x]])])

T655(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, len(x)])
    v4 = P[here + 4]([d, [[x, v3], v3]])
    return P[here + 7]([d, [0, v4, 0]])

T656(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 4]([d, [x[0][0], x[0][1][x[1]]]])])

T657(P, here, a):
    d, x = a[0], a[1]
    return P[here + 6]([d, [x[0][0], x[2], x[0][1][x[1]]]])

T658(P, here, a):
    d, x = a[0], a[1]
    return len(P[here + 1]([d, [[x[0][0], x[1]], x[0][1]]]))

T659(P, here, a):
    d, x = a[0], a[1]
    return ((x[1] < x[0][1]) * (x[0][0][x[0][1]] < x[0][0][x[1]]))

T660(P, here, a):
    d, x = a[0], a[1]
    return ((x[1] + x[2]) mod 2)

T661(P, here, a):
    d, x = a[0], a[1]
    if P[here + 13]([d, x[1][3]]):
        return P[here + 3]([d, x])
    else:
        return P[here + 1]([d, x])

T662(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 10]([d, x[0]])
    return [v3, P[here + 15]([d, [[[x[0][1], v3], x[1], x[2]], x[3]]])]

T663(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 9]([d, x[0]])
    return [v3, P[here + 17]([d, [[[x[0][1], v3], x[1], x[2]], x[3]]])]

T664(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 1]([d, x])
    return [[v3[0][0], v3[0][1], v3[0][2], P[here + 1]([d, [[0, [0, 1]], v3[0][3]]])], v3[1]]

T665(P, here, a):
    d, x = a[0], a[1]
    return P[here + 18]([d, [[x[0]], x[1]]])

T666(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 20]([d, x[1]])
    v4 = P[here + 1]([d, [x[0][1], x[1]]])
    v5 = P[here + 1]([d, [x[0][1], v3]])
    v6 = P[here + 2]([d, x])
    return [
        P[here + 32]([d, v6[0]]),
        P[here - 1]([d, [v4, v6[1]]]),
        P[here + 32]([d, v6[2]]),
        P[here - 1]([d, [v5, v6[3]]])
    ]

T667(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 48]([d, P[here + 43]([d, concat(x[0], [x[1]])])])
    if v3:
        return [0, [1]]
    else:
        return [0, []]

T668(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 18]([d, x[1]])
    v4 = P[here + 1]([d, [x[0], [x[1], v3]]])
    v5 = P[here + 1]([d, [x[0], [v3, x[1]]]])
    v6 = P[here + 3]([d, [x[0][0], [x[1], v3]]])
    return [v6[0], v4, v6[1], v5]

T669(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 41]([d, concat(x[0][1], [x[1][0]])])
    v4 = P[here - 349]([d, [x[0][2], x[1][1]]])
    v5 = P[here + 67]([d, [x[1][0], v3, v4]])
    return P[here + 1]([d, [x[0][0], v5]])

T670(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 149]([d, [x[0][0], x[1]]])
    return P[here - 100]([d, [x[0][1], v3]])

T671(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 63]([d, [x[0][0], x[1]]])
    v4 = P[here - 63]([d, [x[0][0], [x[1][1], x[1][0]]]])
    return [P[here - 61]([d, [x[0][1], v3]]), P[here - 61]([d, [x[0][1], v4]])]

T672(P, here, a):
    d, x = a[0], a[1]
    if (len(x[1][1]) - 1):
        return P[here + 1]([d, x])
    else:
        return [0, [], [], []]

T673(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1117]([d, [x[0], x[1]]])
    v4 = P[here - 52]([d, [x[1], x[2]]])
    v5 = P[here + 10]([d, [v3, v4]])
    v6 = P[here + 1213]([d, [len(v5), len(v3), v5]])
    v7 = P[here + 1222]([d, [len(v3), len(v3), v6[1]]])
    return [len(v3), v7, v6[1], v6[0]]

T674(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, len(x), 0, 1]])

T675(P, here, a):
    d, x = a[0], a[1]
    if x[2]:
        return (x[0][x[1]][0] = x[1])
    else:
        return 0

T676(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 16]([d, [x[0][0], x[0][1][x[1]]]])])

T677(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [len(x), [0, []]]])
    v4 = P[here + 4]([d, [[0, [1]], v3]])
    v5 = P[here + 5]([d, [[], x]])
    return P[here + 4]([d, [v4, v5]])

T678(P, here, a):
    d, x = a[0], a[1]
    return P[here + 5]([d, [[x[0]], x[1]]])

T679(P, here, a):
    d, x = a[0], a[1]
    return P[here - 4]([d, [[0, []], x[1]]])

T680(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 1]([d, [x[0], x[1]]])])

T681(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][3][x[1]][0]
    v4 = P[here + 1]([d, [[x[0][1], (v3 * x[0][2]), 1, x[0][2]], 0]])
    return P[here - 277](
        [
            d,
            [
                [x[0][0], x[0][1], x[0][2], v4],
                P[here - 270]([d, [x[0][4], x[0][1][((v3 * x[0][2]) + v4)][0]]])
            ]
        ]
    )

T682(P, here, a):
    d, x = a[0], a[1]
    return P[here - 53]([d, [P[here + 2]([d, [0, x[1]]]), P[here + 5]([d, [x[0], x[2]]])]])

T683(P, here, a):
    d, x = a[0], a[1]
    return P[here - 130]([d, [x[0], x[1]]])

T684(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, [x[0][0], x[2]]])
    v4 = P[here + 1]([d, x[3]])
    v5 = P[here + 34]([d, [v3, v4[0][3], v4[1], x[4], x[5]]])
    return P[here + 9]([d, [x[0], x[1], v5]])

T685(P, here, a):
    d, x = a[0], a[1]
    return x

T686(P, here, a):
    d, x = a[0], a[1]
    if len(x[2]):
        v3 = P[here + 1]([d, [x[0], x[2][1]]])
        v4 = P[here + 6]([d, x[1]])
        return [
            P[here + 18]([d, [x[2][0], x[1]]]),
            [x[0][0], P[here + 22]([d, [[v4, x[1]], v3[1]]])]
        ]
    else:
        return []

T687(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, [x[1][1], x[0][1]]])
    v4 = P[here - 8]([d, [x[0][0], v3]])
    v5 = primitive(0, [v4, []])
    return P[here - 8]([d, [x[0][0], v5]])

T688(P, here, a):
    d, x = a[0], a[1]
    return P[here + 16]([d, [P[here + 16]([d, [x[0][0], x[1]]]), x[0][1]]])

T689(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 22]([d, [x[0][0], x[0][1][x[1]]]])])

T690(P, here, a):
    d, x = a[0], a[1]
    if len(x[2]):
        return P[here + 1000]([d, [x[0], x[2]]])
    else:
        return []

T691(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1000]([d, x[0]])
    v4 = P[here + 2000]([d, [v3, x[1]]])
    v5 = P[here + 3000]([d, [v3, x[0][1]]])
    return P[here + 4000]([d, [v4, v5, (v3[10][3] * v3[10][2])]])

T692(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 4000]([d, [x[0][0], x[0][2], x[0][3][1]]])
    v4 = P[here + 5000]([d, [v3[2][3], x[0][3][2]]])
    v5 = P[here + 5000]([d, [v3[2][3], x[0][3][1]]])
    v6 = P[here + 6000]([d, [x[1], v3[2][2]]])
    v7 = P[here + 7000]([d, [x[1], v3[2][2]]])
    v8 = P[here + 8000]([d, [v4, v5, v6]])
    v9 = P[here + 9000]([d, [v4, v5]])
    return [v3[0], v3[1], x[2], x[0][3][1], v4, v5, v6, v7, v8, v9, v3[2]]

T693(P, here, a):
    d, x = a[0], a[1]
    return P[here + 10000]([d, [x[0], P[here + 9000]([d, [x[1][0], x[1][1][1]]])]])

T694(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 10000]([d, [x[1], x[0][10], x[0][4]]])
    if len(x[0][3]):
        v4 = P[here + 50001]([d, [x[0][9], x[0][8]]])
        v4 = P[here + 11000]([d, [x[0][6], v4, x[0][10]]])
    else:
        v4 = []
    if len(x[0][7]):
        v5 = P[here + 12000](
            [
                d,
                [
                    [
                        x[0][10],
                        P[here + 47000](
                            [d, [x[0][7][0][2], x[0][10], x[0][7][0][0], x[0][7][0][1]]]
                        )
                    ],
                    x[0][7]
                ]
            ]
        )
    else:
        v5 = []
    return P[here + 13000]([d, [P[here + 13000]([d, [v3, v4]]), v5]])

T695(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 13000]([d, x[0][0]])
    v4 = P[here + 2000]([d, [x[2], P[here + 12000]([d, [P[here + 7000]([d, [v3, x[0]]]), x[1]]])]])
    v5 = P[here + 14000]([d, [x[2], v4]])
    return [x[0][0], v5]

T696(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 14000]([d, [x[0], x[1]]])
    v4 = P[here + 15000]([d, [x[0], v3]])
    v5 = len(x[1])
    v6 = len(x[1][0])
    v7 = [P[here + 16000]([d, v6]), P[here + 16000]([d, v5]), v5, v6]
    v8 = (v6 * v5)
    v9 = P[here + 17000]([d, [x[2], v7]])
    return [P[here + 1000]([d, [v8, v4]]), P[here + 1000]([d, [v8, v9]]), v7]

T697(P, here, a):
    d, x = a[0], a[1]
    return P[here + 18000]([d, P[here + 16000]([d, [[x[0], x[1]], P[here + 14000]([d, x[1]])]])])

T698(P, here, a):
    d, x = a[0], a[1]
    return P[here + 16999]([d, [x[1], x[0][0][((x[1] * (2 * x[0][1])) + x[1])][1][1]]])

T699(P, here, a):
    d, x = a[0], a[1]
    return [x[0], x[1]]

T700(P, here, a):
    d, x = a[0], a[1]
    return P[here + 17000](
        [d, P[here + 18000]([d, [[x[0], x[1]], P[here + 13000]([d, (x[1] * x[1])])]])]
    )

T701(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][0][(((x[1] div x[0][1]) * (2 * x[0][1])) + (x[1] mod x[0][1]))]
    if (((x[1] div x[0][1]) - (x[1] mod x[0][1])) + ((x[1] mod x[0][1]) - (x[1] div x[0][1]))):
        if len(v3):
            return [[(x[1] div x[0][1]), (x[1] mod x[0][1]), v3[0]]]
        else:
            return []
    else:
        return []

T702(P, here, a):
    d, x = a[0], a[1]
    return P[here + 19000]([d, [x[0], x[1], P[here + 18000]([d, [x[2], x[2]]])]])

T703(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 17998]([d, [x[0][0], x[0][1][x[1]]]])])

T704(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 25998]([d, [x[0][0], x[0][1][x[1]]]])])

T705(P, here, a):
    d, x = a[0], a[1]
    return P[here + 12000]([d, P[here + 17000]([d, [x, P[here + 8000]([d, x[1][2]])]])])

T706(P, here, a):
    d, x = a[0], a[1]
    v3 = primitive(10, [x[0][0][((x[1] * (2 * x[0][1][2])) + x[1])][1], x[0][2]])
    return P[here + 17999]([d, [[x[0][1], x[1]], v3]])

T707(P, here, a):
    d, x = a[0], a[1]
    return P[here + 18000]([d, [[x[0], x[2]], x[1]]])

T708(P, here, a):
    d, x = a[0], a[1]
    return P[here + 24008]([d, [x[0][0], x[1], x[0][1]]])

T709(P, here, a):
    d, x = a[0], a[1]
    return P[here + 18000]([d, [x[0], x[1]]])

T710(P, here, a):
    d, x = a[0], a[1]
    return P[here + 13999](
        [d, [x[0][1], P[here + 34999]([d, [x[1][2], x[0][0], x[1][0], x[1][1]]])]]
    )

T711(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 15000]([d, x[0][2]])
    v4 = P[here + 15008]([d, [v3, x[0][0]]])
    v5 = len(x[1])
    v6 = len(x[1][0])
    v7 = P[here + 16000]([d, [[v4, x[1], v5], P[here + 2000]([d, (v6 * v5)])]])
    return [v7, P[here - 2000]([d, v7])]

T712(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 14000]([d, x[0][2]])
    v4 = P[here + 14008]([d, [v3, x[0][0]]])
    v5 = P[here + 14022]([d, [[v3, v4], x[0][1][1]]])
    return P[here + 16000]([d, [[x[1][1], x[1][0]], v5]])

T713(P, here, a):
    d, x = a[0], a[1]
    return P[here + 8999]([d, [P[here + 8999]([d, [x[0][0], x[1]]]), x[0][1]]])

T714(P, here, a):
    d, x = a[0], a[1]
    return P[here + 3000]([d, P[here + 15000]([d, [[x[0], x[1]], P[here - 1000]([d, x[1][2]])]])])

T715(P, here, a):
    d, x = a[0], a[1]
    return P[here + 8999]([d, [[x[0][1], x[1]], x[0][0]]])

T716(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 16001]([d, [x[0][0], x[0][1][x[1]]]])])

T717(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 17000]([d, [x[0][0], x[0][1][x[1]]]])])

T718(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [[], x, []]])

T719(P, here, a):
    d, x = a[0], a[1]
    return P[here - 9004]([d, [x[1], x[2]]])

T720(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 18001]([d, [x[0][0], x[0][1][x[1]]]])])

T721(P, here, a):
    d, x = a[0], a[1]
    return P[here + 2]([d, [[x[0], x[1]], x[2]]])

T722(P, here, a):
    d, x = a[0], a[1]
    return P[here + 4]([d, [x[0][0], x[0][1], x[1]]])

T723(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0], x[1], (len(x[1][1]) - 1)]])
    v4 = P[here + 2]([d, [(len(x[1][1]) - 1), (len(x[0][1]) - 1), (len(x[1][1]) - 1)]])
    v5 = P[here + 21]([d, [[v3, x[2]], v4, 0]])
    return v5[1]

T724(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, x[1][1]])
    v4 = P[here + 5]([d, [x[2], v3]])
    return [x[0][0], P[here + 8]([d, [x[0][1], v4]])]

T725(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 10]([d, [x[0], [0, []]]])
    v4 = P[here + 10]([d, [x[1], v3]])
    v5 = P[here + 13]([d, [x[0], x[2], v4]])
    return [v5, v3]

T726(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 17001]([d, [x[0][0], x[0][1][x[1]]]])])

T727(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 16998]([d, [x[0][0], x[0][1][x[1]]]])])

T728(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 15001]([d, [x[0][0], x[0][1][x[1]]]])])

T729(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, [x[1], x[0][10]]])
    v4 = primitive(3, [x[0][0], x[0][1], v3])
    v5 = P[here + 22000]([d, [x[1], x[0][2], x[0][3], x[0][10][2], x[0][10][3]]])
    return P[here + 1]([d, [x[0], v5, P[here - 9000]([d, [P[here - 21000]([d, v5]), v4[0]]])]])

T730(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, [x[2], x[0][10]]])
    v4 = P[here + 10]([d, [x[0], v3[0]]])
    return P[here - 9001](
        [
            d,
            [
                x[1],
                P[here + 9](
                    [
                        d,
                        [
                            x[0][7],
                            x[0][10],
                            P[here + 17999]([d, v3[1]]),
                            P[here + 8]([d, [x[0][6], v4[1], x[0][10]]])
                        ]
                    ]
                )
            ]
        ]
    )

T731(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 21002]([d, x[0]])
    return P[here + 1998]([d, [P[here + 998]([d, [x[1][2], v3]]), x[1][1], x[1][2], x[1][3]]])

T732(P, here, a):
    d, x = a[0], a[1]
    return [
        P[here + 3997](
            [
                d,
                [
                    [x[0], x[1][2], P[here - 17003]([d, x[1][3]])],
                    P[here - 17003]([d, x[1][2]])
                ]
            ]
        ),
        P[here + 5997]([d, [[x[0], x[1][2]], P[here - 17003]([d, x[1][2]])]])
    ]

T733(P, here, a):
    d, x = a[0], a[1]
    return P[here + 4996]([d, [[x[0][0], x[0][1], x[1]], x[0][2]]])

T734(P, here, a):
    d, x = a[0], a[1]
    return (x[0][0][(x[0][2] + (x[0][1] * x[1]))] div x[0][1])

T735(P, here, a):
    d, x = a[0], a[1]
    return (x[0][0][x[1]] mod x[0][1])

T736(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 6993]([d, [x[1][1], 0]])
    if x[1][0]:
        return P[here + 7993]([d, [x[0], v3, x[2]]])
    else:
        return P[here + 7993]([d, [P[here - 21007]([d, x[0]]), v3, x[2]]])

T737(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][0][x[2]]
    return P[here - 9008](
        [
            d,
            [
                P[here + 9992](
                    [
                        d,
                        [
                            [x[0][2], v3[0]],
                            P[here - 1]([d, [v3[1], x[0][1][x[2]], x[0][2][0]]])
                        ]
                    ]
                ),
                x[1]
            ]
        ]
    )

T738(P, here, a):
    d, x = a[0], a[1]
    return P[here + 8991](
        [d, [x, P[here - 17009]([d, len(x[0])]), P[here - 17009]([d, (x[2][3] * x[2][2])])]]
    )

T739(P, here, a):
    d, x = a[0], a[1]
    return P[here - 9010](
        [
            d,
            [
                if_value(
                    x[2],
                    P[here + 11990]([d, [x[0][0][2], x[1], x[0][0][0], x[0][0][1]]]),
                    P[here - 17010]([d, (x[1][3] * x[1][2])])
                ),
                x[3]
            ]
        ]
    )

T740(P, here, a):
    d, x = a[0], a[1]
    if len(x[0][3]):
        return P[here + 14989](
            [d, [x[0][9], x[0][8], P[here + 15989]([d, [x[0][4], x[0][5], x[1]]])]]
        )
    else:
        return [1, P[here + 16989]([d, [[], x[0][6]]])]

T741(P, here, a):
    d, x = a[0], a[1]
    return [0, []]

T742(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1000]([d, [[x[0], x[1], x[2]], P[here - 19000]([d, (x[3] * x[2])])]])

T743(P, here, a):
    d, x = a[0], a[1]
    return add(
        x[0][1][(x[1] mod x[0][2])],
        (x[0][2] * x[0][0][(x[1] mod x[0][2])][(x[1] div x[0][2])])
    )

T744(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 1001]([d, [x[0][0], x[0][1][x[1]]]])])

T745(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 3998]([d, [x[0][0], x[0][1][x[1]]]])])

T746(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 4997]([d, [x[0][0], x[0][1][x[1]]]])])

T747(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 5996]([d, [x[0][0], x[0][1][x[1]]]])])

T748(P, here, a):
    d, x = a[0], a[1]
    if x[1]:
        v3 = P[here - 17000]([d, [x[0], x[0]]])
        if (x[1] mod 2):
            v4 = P[here - 17000]([d, [x[0], x[2]]])
        else:
            v4 = x[2]
        return P[here]([d, [v3, (x[1] div 2), v4]])
    else:
        return x[2]

T749(P, here, a):
    d, x = a[0], a[1]
    return P[here - 8994]([d, [x[0][0], x[2], x[0][1][x[1]]]])

T750(P, here, a):
    d, x = a[0], a[1]
    return P[here - 8000](
        [
            d,
            [
                P[here + 1]([d, [x[1], x[0][0][0], x[0][0][2], x[0][1]]]),
                x[0][0][1],
                x[0][0][2],
                x[0][0][3]
            ]
        ]
    )

T751(P, here, a):
    d, x = a[0], a[1]
    return P[here + 999]([d, [[x[0], x[1], x[3]], P[here - 27001]([d, x[2]])]])

T752(P, here, a):
    d, x = a[0], a[1]
    if (x[1] = x[0][2]):
        return x[0][0]
    else:
        return x[0][1]

T753(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 1000]([d, [x[0][0], x[0][1][x[1]]]])])

T754(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 33000]([d, x[0]])
    return P[here - 10000](
        [
            d,
            [
                P[here + 1000]([d, [[x[0], v3, x[1][0], x[2], x[3]], x[1][1]]]),
                P[here + 2000]([d, [[x[2], x[3]], x[1][1]]]),
                x[1][2],
                x[1][3]
            ]
        ]
    )

T755(P, here, a):
    d, x = a[0], a[1]
    if (x[1] = x[0][4]):
        return x[0][0]
    else:
        if (x[1] = x[0][3]):
            return x[0][1]
        else:
            return x[0][2]

T756(P, here, a):
    d, x = a[0], a[1]
    if (x[1] = x[0][0]):
        return x[0][1]
    else:
        if (x[1] = x[0][1]):
            return x[0][0]
        else:
            return x[1]

T757(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 2000]([d, [x[0][0], x[0][1][x[1]]]])])

T758(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 2]([d, x])
    v4 = P[here + 26]([d, [[1, [1]], x[2]]])
    v5 = P[here + 9]([d, [v3, v4]])
    if is_number(v5):
        return 0
    else:
        return [1, P[here + 3]([d, [len(x[0]), v5[1]]])]

T759(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 9]([d, v3])
    return P[here + 5]([d, [len(x[0]), P[here + 2]([d, [len(x[0]), v4[0]]])]])

T760(P, here, a):
    d, x = a[0], a[1]
    return [(len(x[0]) + len(x[1])), len(x[0]), P[here + 30]([d, [x[0], x[1]]])]

T761(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, (len(x[1]) - x[0]), 0, []]])

T762(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [x[0][1][(x[0][0] + x[1])]])

T763(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 5]([d, [x[0][0], x[0][1][x[1]]]])])

T764(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [len(x[3]), x[2]]])
    v4 = P[here + 4]([d, [v3, x[3]]])
    return P[here + 5]([d, [x[0], x[1], v4]])

T765(P, here, a):
    d, x = a[0], a[1]
    if len(x[1]):
        v3 = P[here + 2]([d, [x[1][0], x[0][0][0]]])
        if is_number(v3):
            return 0
        else:
            v4 = P[here + 6]([d, x[0]])
            v5 = P[here + 3]([d, x[1]])
            v6 = P[here + 3]([d, x[0][0]])
            v7 = P[here + 11]([d, [v3[1], v6]])
            v8 = P[here + 14]([d, [v5, v7]])
            v9 = P[here]([d, [v4, v8]])
            if is_number(v9):
                return 0
            else:
                return [1, P[here + 17]([d, [[v3[1]], v9[1]]])]
    else:
        return [1, []]

T766(P, here, a):
    d, x = a[0], a[1]
    if is_number(x[2]):
        return 0
    else:
        v3 = P[here + 19]([d, [x[0], x[2][1]]])
        return [1, P[here + 23]([d, [x[0], v3, x[1]]])]

T767(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 47]([d, x])
    if len(v3[1]):
        return 0
    else:
        return [1, P[here + 46]([d, x])]

T768(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 34]([d, [x[0][0], x[0][1][x[1]]]])])

T769(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here + 30]([d, [x[0][0][x[1]], x[0][1][x[1]]]])])

T770(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [(x[0] - len(x[1])), [0, []]]])
    return P[here - 3]([d, [x[1], v3]])

T771(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [[], x[2], x[1][1][0]]])
    return P[here + 9]([d, [x[0], x[1], v3]])

T772(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x[1], x[2]]])

T773(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 16990]([d, [x[0][0], x[0][1][x[1]]]])])

T774(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 35000]([d, len(x)])
    v4 = P[here + 1000]([d, [[x, v3], v3]])
    return P[here + 2000]([d, [0, v4, 0]])

T775(P, here, a):
    d, x = a[0], a[1]
    return len(P[here + 2999]([d, [[x[0][0], x[1]], x[0][1]]]))

T776(P, here, a):
    d, x = a[0], a[1]
    return P[here - 1999]([d, [x[0][0], x[2], x[0][1][x[1]]]])

T777(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 3000]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T778(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here - 39000]([d, x[3]])
    v4 = P[here + 2000]([d, [x, v3]])
    v5 = P[here + 4000]([d, [[v4, v3], v3]])
    v6 = [x[4], P[here - 44000]([d, [[P[here - 39000]([d, x[4]])], x[2]]])]
    v7 = P[here + 7000]([d, [[x, v5, v6], v3]])
    return P[here - 20000]([d, [v7, v5, x[3], x[4]]])

T779(P, here, a):
    d, x = a[0], a[1]
    return P[here + 2999]([d, [[x[0], x[1]], P[here - 39001]([d, x[0][3]])]])

T780(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][0][1][((x[0][1] * x[0][0][3]) + x[1])]
    if len(v3):
        return primitive(1,
            [
                [v3[1][0], P[here - 44002]([d, [v3[1][1], x[0][0][2]]])],
                P[here - 31002]([d, [P[here - 43002]([d, v3[0]]), x[0][0][0]]])
            ]
        )
    else:
        return 0

T781(P, here, a):
    d, x = a[0], a[1]
    return at(
        P[here + 5997]([d, [x[0][0][x[1]], x[0][1]]]),
        len(P[here + 4997]([d, [[x[0][0], x[1]], x[0][1]]]))
    )

T782(P, here, a):
    d, x = a[0], a[1]
    if (x[1] < x[0][1]):
        return P[here + 996]([d, [x[0][0][x[1]], x[0][0][x[0][1]]]])
    else:
        return 0

T783(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][0][1][((x[1] * x[0][0][3]) + x[0][1][x[1]])]
    v4 = P[here - 43006]([d, v3[0]])
    v5 = primitive(3, [v3[1], x[0][2], P[here - 31006]([d, [v4, x[0][0][0]]])])
    return P[here - 31006]([d, [P[here - 43006]([d, v5[0]]), v4]])

T784(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 2001]([d, [x[0][0], x[0][1][x[1]]]])])

T785(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 3000]([d, [x[0][0], x[0][1][x[1]]]])])

T786(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 3999]([d, [x[0][0], x[0][1][x[1]]]])])

T787(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 4998]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T788(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][x[1]]
    if P[here - 5997]([d, [x[0][0], v3]]):
        return concat(x[2], [v3])
    else:
        return x[2]

T789(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [P[here - 6996]([d, [x[0][0], x[0][1][x[1]]]])])

T790(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    v4 = P[here + 2]([d, v3[0]])
    v5 = P[here + 3]([d, v4])
    v6 = P[here + 4]([d, v5])
    v7 = P[here + 20]([d, [v3[1], v6[1]]])
    return P[here + 5]([d, [v6[0], v7]])

T791(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 999]([d, x[0][2]])
    v4 = P[here + 1030]([d, [x[0][0], x[1][0], 64]])
    v5 = P[here + 1027]([d, v4])
    v6 = [P[here + 1024]([d, x[0][0]]), P[here + 1024]([d, x[1][0]])]
    v7 = P[here + 1149]([d, [[x[0][0], x[1][0]], x[1][1]]])
    v8 = P[here + 1149]([d, [[x[0][0], x[1][0]], P[here + 1145]([d, [v6[1], x[1][1]]])]])
    v9 = P[here + 1062]([d, [[x[0][0], x[1][0]], x[1][1], v4[0][0]]])
    return [
        [
            [
                [
                    x[0],
                    [x[0][0], x[1][0]],
                    x[1][1],
                    len(v3),
                    63443466092942082051716694667580740401432758087272596099400947187607352115200000000000000,
                    v3,
                    [x[0][0], v6],
                    (x[0][0] + x[1][0])
                ],
                v5,
                0,
                [],
                [],
                v9,
                [],
                0,
                v9,
                v3,
                [],
                v4[0],
                [],
                [],
                []
            ],
            0
        ],
        [
            x[0],
            [x[0][0], x[1][0]],
            x[1][1],
            [x[0][0], v7, v8, [x[0][0], v6]],
            x[1][2],
            ((9 * x[1][0]) div 10)
        ]
    ]

T792(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1998]([d, x])
    v4 = P[here + 2000]([d, [x[0][0], v3, 0]])
    v5 = P[here + 2000]([d, [x[0][0], v3, 1]])
    return [x[0][0][0], x[0][0][1], x[0][0][2], v4, v5, v3[1]]

T793(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 301007]([d, [x[1][1], 64]])
    v4 = len(P[here + 301637]([d, x[0][2]]))
    return P[here + 300997](
        [d, [[[x[0], x[1], x[2], x[3], x[4], x[5], v3, v4, len(v3)], 0, [], [], [], 0], []]]
    )

T794(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 600996]([d, x])
    return P[here + 601024]([d, v3])

T795(P, here, a):
    d, x = a[0], a[1]
    return P[here + 31]([d, P[here + 28]([d, [0, P[here + 25]([d, [x[0], x[1]]]), []]])])

T796(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 44]([d, [x[0][1], x[0][2], x[1][1]]])
    v4 = P[here + 94]([d, [x[0][0][0], v3]])
    v5 = P[here + 1]([d, [x[0][3], x[1][0]]])
    v6 = P[here + 114]([d, [x[0][0][4], v5]])
    v7 = P[here + 2]([d, [x[0][0][5], x[0][4], x[0][5]]])
    return [
        v5,
        P[here - 3000005](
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

T797(P, here, a):
    d, x = a[0], a[1]
    v3 = primitive(3, [x[0][1], x[0][2], P[here - 2999717]([d, [x[0][3][1][0], x[1], x[0][0]]])])
    return P[here + 117]([d, [x[0][3], v3[0]]])[0]

T798(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][x[1]]
    return P[here + 125]([d, [x[0], x[1], [v3[0], v3[1], (v3[2] - (v3[2] - x[2])), v3[3]]]])

T799(P, here, a):
    d, x = a[0], a[1]
    if len(x[2][1]):
        v3 = P[here + 33]([d, [x[2][0], x[2][1][0]]])
        if len(x[1]):
            v4 = P[here + 33]([d, [P[here + 127]([d, x[1][0]]), v3]])
            return [
                x[1][0],
                [x[1][1][0], P[here + 21]([d, [concat(x[1][1][1], [v4]), x[2][1][1][1]]])]
            ]
        else:
            return [v3, x[2][1][1]]
    else:
        return x[1]

T800(P, here, a):
    d, x = a[0], a[1]
    return P[here - 26]([d, [x[0][0], x[2], x[0][1][x[1]]]])

T801(P, here, a):
    d, x = a[0], a[1]
    return concat(x[2], [(if (x[1] = x[0][1]) then x[0][2] else x[0][0][x[1]])])

T802(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1](
        [d, [x[0], x[1], x[2], P[here + 7]([d, x[1]]), P[here + 4]([d, [x[1], x[2]]])]]
    )

T803(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, x[4], 0, []]])

T804(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 7]([d, [[x[1], []], x[0][1], x[0][2]]])[1]
    v4 = P[here + 10]([d, [v3, x[0][3]]])
    if P[here + 22]([d, [v4, v3]]):
        return concat(x[2], [[P[here + 19]([d, [v3, x[0][3]]]), P[here + 25]([d, [x[0][0], v4]])]])
    else:
        return x[2]

T805(P, here, a):
    d, x = a[0], a[1]
    return P[here + 1]([d, [x, x[2], 0, x[0]]])

T806(P, here, a):
    d, x = a[0], a[1]
    return [(x[2][0] div x[0][1]), concat(x[2][1], [(x[2][0] mod x[0][1])])]

T807(P, here, a):
    d, x = a[0], a[1]
    if P[here + 1]([d, [x[1], x[0]]]):
        return 1
    else:
        return 0

T808(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, [x[0][1], x[2]]])
    return P[here + 13]([d, [x[0], x[1], v3]])

T809(P, here, a):
    d, x = a[0], a[1]
    return P[here - 11]([d, [(x[0][0] + x[0][1]), P[here - 24]([d, [x[0][0], x[1]]])]])

T810(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 1]([d, x])
    if v3[0]:
        if v3[1]:
            v4 = P[here - 3001999]([d, v3[2]])
        else:
            v4 = P[here - 3002000]([d, v3[2]])
        return P[here]([d, [v3[3], v4]])
    else:
        return v3[1]

T811(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 10]([d, x])
    if (v3[0] = 2):
        return P[here]([d, v3[1]])
    else:
        return v3

T812(P, here, a):
    d, x = a[0], a[1]
    v3 = P[here + 157]([d, [x[0][1], x[0][2], x[0][5]]])
    v4 = P[here + 1]([d, [x, len(x[1][0]), v3]])
    v5 = P[here + 337]([d, [0, v4]])
    return P[here + 423]([d, [x[0][1], x[0][2], v5]])

T813(P, here, a):
    d, x = a[0], a[1]
    v3 = x[0][1][0][x[1]][x[0][2]]
    v4 = x[0][1][1][x[1]]
    v5 = P[here + 1]([d, [0, v4[(x[0][2] + 1)], x[0][0][5]]])
    v6 = P[here + 22]([d, [x[0][0][1], v3, [], v4[0][1], x[0][0][4]]])
    if (v6 = x[0][0][4]):
        v7 = P[here + 153]([d, [x[0][0][1], v3, v5]])
        return P[here + 337]([d, [x[2], v7]])
    else:
        return x[2]

T814(P, here, a):
    d, x = a[0], a[1]
    return P[here + 470]([d, [x[2][1], x[1]]])

T815(P, here, a):
    d, x = a[0], a[1]
    if len(x[0][10]):
        return P[here + 5]([d, x])
    else:
        return P[here + 1]([d, x])

T816(P, here, a):
    d, x = a[0], a[1]
    if (x[0][7] = x[0][0][3]):
        return P[here + 1]([d, x])
    else:
        v3 = P[here + 15]([d, [x[0][0][1], x[0][8], x[0][11][1], x[0][0][4], x[0][0][4], x[0][9]]])
        if len(v3):
            return P[here + 2]([d, [x[0], v3]])
        else:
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
                        x[0][8],
                        x[0][9],
                        x[0][10],
                        x[0][11],
                        concat(x[0][12], [[x[0][8], v3]]),
                        x[0][13],
                        x[0][14]
                    ],
                    0
                ]
            ]
~~~
