def count_digit_steps(text: str) -> int:
    res = 0
    if len(text) <= 1:
        return 0
    for i in range(1, len(text)):
        if text[i].isdigit() and \
        text[i-1].isdigit() and \
        int(text[i-1]) + 1 == int(text[i]):
            res += 1
    return res




