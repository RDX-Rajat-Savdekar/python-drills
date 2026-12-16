# id: str-21
# title: f-string alignment and widths
# section: 02-strings
# tags: str, f-string, format
# gotcha: In f-strings, > right-aligns, < left-aligns, ^ centers inside a fixed width; zero pad with 0.
# why: printing tables, LLD toString and receipts, board display
n, name = 7, "ab"
print(f"[{name:>5}]", f"[{name:<5}]", f"[{name:^5}]")
print(f"{n:03d}", f"{3.14159:.2f}", f"{n:>4}")
print(f"{n=}")
# expect:
# [   ab] [ab   ] [ ab  ]
# 007 3.14    7
# n=7
