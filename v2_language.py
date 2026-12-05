"""Evaluate the authors' expression programs directly on immutable values."""

from dataclasses import dataclass

from v2_machine import _binary, read_program


@dataclass(frozen=True, slots=True)
class _Value:
    data: int | tuple
    cells: int
    weight: int


def _number(n):
    return _Value(n, 2, n.bit_length() + 2)


def _list_header(count, cells):
    return 4 + count.bit_length() + cells.bit_length()


def _list(entries):
    cells = sum(entry.cells for entry in entries)
    header = _list_header(len(entries), cells)
    return _Value(entries, cells + 3, header + sum(entry.weight for entry in entries))


def _wrap(value):
    if type(value) is int and value >= 0:
        return _number(value)
    if isinstance(value, (list, tuple)):
        return _list(tuple(map(_wrap, value)))
    raise ValueError("expected a natural number or a list of values")


def _unwrap(value):
    if type(value.data) is int:
        return value.data
    return [_unwrap(child) for child in value.data]


def _step(expr, env, functions):
    op, *args = expr
    if op == "nat":
        return _number(args[0])
    if op == "nil":
        return _list(())
    if op == "var":
        return env[args[0]]
    if op == "arith":
        a = yield args[1], env
        b = yield args[2], env
        return _number(_binary(args[0], a.data, b.data))
    if op == "snoc":
        a = yield args[0], env
        b = yield args[1], env
        old_header = _list_header(len(a.data), a.cells - 3)
        new_header = _list_header(len(a.data) + 1, a.cells - 3 + b.cells)
        return _Value(a.data + (b,), a.cells + b.cells, a.weight - old_header + b.weight + new_header)
    if op == "get":
        a = yield args[0], env
        i = yield args[1], env
        return a.data[i.data]
    if op in ("length", "isNat"):
        a = yield args[0], env
        return _number(len(a.data) if op == "length" else int(type(a.data) is int))
    if op == "ite":
        a = yield args[0], env
        return (yield args[1] if a.data else args[2], env)
    if op == "let":
        a = yield args[0], env
        return (yield args[1], (*env, a))
    if op == "call":
        a = yield args[1], env
        return (yield functions[args[0]], (a,))
    raise ValueError(f"unknown operation in primitive-free program: {op}")


def evaluate(lines, argument):
    """Run the named entry in a primitive-free export and return its value and language cost."""
    entry, *functions = read_program(lines)
    stack = [_step(functions[entry], (_wrap(argument),), functions)]
    result = None
    cost = 0
    while stack:
        try:
            subexpression, env = stack[-1].send(result)
        except StopIteration as finished:
            stack.pop()
            result = finished.value
            cost += result.weight + 1
        else:
            stack.append(_step(subexpression, env, functions))
            result = None
    return _unwrap(result), cost
