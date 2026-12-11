def clock_text(seconds: int) -> str:
    ts = 24 * 60 * 60
    res = seconds % ts
    h: int = res // (60 * 60)
    m: int = (res // 60) % 60
    s: int = res % 60 
    return f"{h:02d}:{m:02d}:{s:02d}"


