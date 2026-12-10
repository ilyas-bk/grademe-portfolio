def is_alpha_palindrome(text: str) -> bool:
    s = "".join([c.lower() for c in text if c.isalpha()])
    if s == "":
        return False
    return s == s[::-1]

