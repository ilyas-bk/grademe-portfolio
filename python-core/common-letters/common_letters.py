def common_letters(left: str, right: str) -> str:
    res = ""
    for c in left:
        if c in right and c not in res:
            res += c
    return res

