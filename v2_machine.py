"""Serial interpreter for GraphIsomorphismLog2's log-cost natural-number RAM."""

import json


def _decimal_natural(digits):
    if digits.startswith("-"):
        raise ValueError("the machine program requires natural numbers")
    value = 0
    for start in range(0, len(digits), 1000):
        chunk = digits[start:start + 1000]
        value = value * 10 ** len(chunk) + int(chunk)
    return value


def read_program(lines):
    """Read the procedures emitted by ExportMachine.lean in index order."""
    return tuple(json.loads(line, parse_int=_decimal_natural) for line in lines)


def _binary(op, a, b):
    if op == "add":
        return a + b
    if op == "sub":
        return max(0, a - b)
    if op == "mul":
        return a * b
    if op == "div":
        return a // b if b else 0
    if op == "mod":
        return a % b if b else a
    if op == "lt":
        return int(a < b)
    if op == "eq":
        return int(a == b)
    raise ValueError(f"unknown binary operation {op}")


def _value(expr, registers, memory):
    pending = [(expr, False)]
    values = []
    cost = 0
    while pending:
        node, ready = pending.pop()
        op, *args = node
        cost += int(ready or op in ("const", "reg"))
        if op == "const":
            value = args[0]
            values.append(value)
            cost += value.bit_length()
        elif op == "reg":
            value = registers.get(args[0], 0)
            values.append(value)
            cost += value.bit_length()
        elif op == "load":
            if not ready:
                pending.extend(((node, True), (args[0], False)))
                continue
            address = values.pop()
            value = memory.get(address, 0)
            values.append(value)
            cost += address.bit_length() + value.bit_length()
        elif op == "bin":
            if not ready:
                pending.extend(((node, True), (args[2], False), (args[1], False)))
                continue
            b, a = values.pop(), values.pop()
            values.append(_binary(args[0], a, b))
            cost += a.bit_length() + b.bit_length()
        else:
            raise ValueError(f"unknown expression {op}")
    return values[0], cost


def run(program, memory):
    """Run procedure 0 and return final memory, its result, and exact RAM cost."""
    mem = dict(memory)
    frames = [([("call", 0, 0, ())], {}, 0)]
    cost = 0
    while frames:
        statements, registers, destination = frames[-1]
        if not statements:
            frames.pop()
            if frames:
                frames[-1][1][destination] = 0
            else:
                return mem, registers[0], cost
            continue
        node = statements.pop()
        op, *args = node
        cost += 1
        if op == "nop":
            continue
        if op == "seq":
            statements.extend((args[1], args[0]))
            continue
        if op == "call":
            destination, proc, expressions = args
            child = {}
            for i, expr in enumerate(expressions):
                child[i], amount = _value(expr, registers, mem)
                cost += amount
            frames.append(([program[proc]], child, destination))
            continue
        if op == "assign":
            destination, expr = args
            registers[destination], amount = _value(expr, registers, mem)
            cost += amount
            continue

        v, amount = _value(args[0], registers, mem)
        cost += amount
        if op == "store":
            value, amount = _value(args[1], registers, mem)
            mem[v] = value
            cost += amount + v.bit_length() + value.bit_length()
        elif op == "cond":
            statements.append(args[1] if v else args[2])
        elif op == "loop":
            if v:
                statements.extend((node, args[1]))
        elif op == "ret":
            frames.pop()
            frames[-1][1][destination] = v
        else:
            raise ValueError(f"unknown statement {op}")


def value_input(value):
    """Encode a primitive input as a value at address 0."""
    cells = []

    def write(v):
        if type(v) is int and v >= 0:
            cells.extend((0, v))
            return
        if not isinstance(v, (list, tuple)):
            raise ValueError("expected a natural number or a list of values")
        start = len(cells)
        cells.extend((1, len(v), 0))
        for child in v:
            write(child)
        cells[start + 2] = len(cells) - start - 3

    write(value)
    return {i: v for i, v in enumerate(cells) if v}


def value_answer(memory, address):
    """Decode the primitive's returned value at its specified address."""
    def read(start):
        tag, count = memory.get(start, 0), memory.get(start + 1, 0)
        if tag == 0:
            return count, start + 2
        if tag != 1:
            raise ValueError("invalid value tag")
        end = start + 3 + memory.get(start + 2, 0)
        pos = start + 3
        children = []
        for _ in range(count):
            if pos >= end:
                raise ValueError("the value's list header exceeds its payload")
            child, pos = read(pos)
            children.append(child)
        if pos != end:
            raise ValueError("the value's list payload length differs from its header")
        return children, pos

    return read(address)[0]


def graph_input(x, y):
    """Encode two equal-order adjacency matrices in Statement.Main's layout."""
    n = len(x)
    if n != len(y):
        raise ValueError("expected square matrices of equal order")
    memory = {0: n} if n else {}
    for side, matrix in enumerate((x, y)):
        for i, row in enumerate(matrix):
            if len(row) != n or any(type(bit) is not int or bit not in (0, 1) for bit in row):
                raise ValueError("expected square matrices of integer adjacency bits")
            if row[i] or any(row[j] != matrix[j][i] for j in range(i)):
                raise ValueError("expected symmetric matrices with zero diagonals")
            start = 1 + side * n * n + i * n
            for j, bit in enumerate(row):
                if bit:
                    memory[start + j] = bit
    return memory


def graph_answer(memory, address, degree):
    """Decode the map and automorphism generators at the returned address."""
    flag = memory.get(address, 0)
    if flag == 0:
        return None
    if flag != 1:
        raise ValueError("the machine returned an invalid graph answer flag")
    representative = tuple(memory.get(address + 1 + i, 0) for i in range(degree))
    expected = tuple(range(degree))
    if tuple(sorted(representative)) != expected:
        raise ValueError("the machine returned an invalid graph permutation")
    count = memory.get(address + degree + 1, 0)
    generators = []
    for i in range(count):
        start = address + degree + 2 + i * degree
        g = tuple(memory.get(start + j, 0) for j in range(degree))
        if tuple(sorted(g)) != expected:
            raise ValueError("the machine returned an invalid automorphism permutation")
        generators.append(g)
    return representative, tuple(generators)
