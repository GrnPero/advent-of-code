from fractions import Fraction

from utils.data_importer import read_input

def part1(data: str):
    rules = parse(data)
    known: dict[str, tuple[int, int]] = {}

    def locate(name):
        if name in known:
            return known[name]
        rule = rules[name]
        if rule[0] == "at":
            pos = (rule[1], rule[2])
        elif rule[0] == "from":
            ox, oy = locate(rule[3])
            pos = (ox + rule[1], oy + rule[2])
        else:  # between
            ax, ay = locate(rule[1])
            bx, by = locate(rule[2])
            pos = ((ax + bx) // 2, (ay + by) // 2)
        known[name] = pos
        return pos

    x, y = locate("SHOVEL")
    return f"{x},{y}"

def part2(data: str):
    # X only appears as "HF is between WQGKGN and X", so solve every line as one linear system
    eqs = equations(data)
    x = solve_axis(eqs, 0)["X"]
    y = solve_axis(eqs, 1)["X"]
    return f"{x},{y}"


def equations(data: str) -> list[tuple[dict[str, Fraction], tuple[int, int]]]:
    # each line becomes (coefficients, (x_const, y_const)) meaning sum(c * var) = const
    eqs = []
    for line in data.strip().splitlines():
        name, rest = line.split(" is ", 1)
        if rest.startswith("at "):
            x, y = map(int, rest[3:].split(","))
            eqs.append(({name: Fraction(1)}, (x, y)))
        elif rest.startswith("between "):
            # 2*name - a - b = 0
            a, b = rest[8:].split(" and ")
            coeffs = {name: Fraction(2)}
            coeffs[a] = coeffs.get(a, 0) - 1
            coeffs[b] = coeffs.get(b, 0) - 1
            eqs.append((coeffs, (0, 0)))
        else:
            # name - other = offset
            offset, other = rest.split(" from ")
            dx, dy = map(int, offset.split(","))
            coeffs = {name: Fraction(1)}
            coeffs[other] = coeffs.get(other, 0) - 1
            eqs.append((coeffs, (dx, dy)))
    return eqs


def solve_axis(eqs, axis: int) -> dict[str, Fraction]:
    # Gauss-Jordan elimination on sparse rows, returns every variable pinned to one value
    pivots: dict[str, tuple[dict[str, Fraction], Fraction]] = {}

    def subtract(row, const, factor, other_row, other_const):
        for var, w in other_row.items():
            row[var] = row.get(var, 0) - factor * w
            if row[var] == 0:
                del row[var]
        return const - factor * other_const

    for coeffs, consts in eqs:
        row = {v: Fraction(c) for v, c in coeffs.items() if c}
        const = Fraction(consts[axis])
        # remove existing pivot variables from this row
        for var, (prow, pconst) in pivots.items():
            if var in row:
                const = subtract(row, const, row[var], prow, pconst)
        if not row:
            assert const == 0, "instructions contradict each other"
            continue
        # make the first remaining variable a new pivot with coefficient 1
        var = next(iter(row))
        f = row[var]
        row = {v: w / f for v, w in row.items()}
        const /= f
        # remove the new pivot from the existing rows
        for pvar, (prow, pconst) in pivots.items():
            if var in prow:
                pivots[pvar] = (prow, subtract(prow, pconst, prow[var], row, const))
        pivots[var] = (row, const)

    return {var: const for var, (row, const) in pivots.items() if len(row) == 1}

def parse(data: str) -> dict[str, tuple]:
    rules = {}
    for line in data.strip().splitlines():
        name, rest = line.split(" is ", 1)
        if rest.startswith("at "):
            x, y = rest[3:].split(",")
            rules[name] = ("at", int(x), int(y))
        elif rest.startswith("between "):
            a, b = rest[8:].split(" and ")
            rules[name] = ("between", a, b)
        else:  # "-2,+8 from X"
            offset, other = rest.split(" from ")
            dx, dy = offset.split(",")
            rules[name] = ("from", int(dx), int(dy), other)  # int() handles "+8" / "-0"
    return rules

if __name__ == "__main__":
    data = read_input(7)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
