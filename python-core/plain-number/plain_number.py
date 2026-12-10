def plain_number(x: float) -> str:
    if 0 < (x % 1):
        return str(x)
    else:
        return str(int(x))

plain_number(-7.0)