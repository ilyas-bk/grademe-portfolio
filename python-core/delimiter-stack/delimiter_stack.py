def delimiters_balanced(text: str) -> bool:
    log = {
        '{': '}',
        '(': ')',
        '[': ']',
    }
    reserve = []

    for c in text:
        if c in log:
            reserve.append(c)
        elif c in log.values():
            if not reserve or log[reserve.pop()] != c:
                return False
    return reserve == []

