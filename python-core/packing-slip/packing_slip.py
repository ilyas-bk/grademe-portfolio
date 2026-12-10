
def count_max(name1, qty1, name2, qty2, name3, qty3, total_s, total):
    m = max(len(name1), len(name2), len(name3), len(total_s))
    m += max(len(str(qty1)), len(str(total)), len(str(qty2)), len(str(qty3)))
    return m + 1

def packing_slip(name1: str, qty1: int, name2: str, qty2: int, name3: str, qty3: int) -> None:
    total = qty1 + qty2 + qty3
    total_s = "Total"
    l = count_max(name1, qty1, name2, qty2, name3, qty3, total_s, total)
    def gap(name, qty):
        g = l - len(name) - len(str(qty))
        return " " * g
    print(f"{name1}{gap(name1, qty1)}{qty1}")
    print(f"{name2}{gap(name2, qty2)}{qty2}")
    print(f"{name3}{gap(name3, qty3)}{qty3}")
    print(f"Total{gap(total_s, total)}{total}", end="")

