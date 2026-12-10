def running_totals(values: list[int]) -> list[int]:
    total = 0
    res = []
    for v in values:
        total += v
        res.append(total)
    return res

