# id: gen-30
# title: except (A, B) tuple
# section: 24-iter-gen-ctx
# tags: except, tuple of exceptions
# gotcha: Catch several types in one clause by passing a tuple, not a comma list.
# why: int() parsing: (ValueError, TypeError)
for v in ["7", "x", None]:
    try:
        print(int(v))
    except (ValueError, TypeError) as e:
        print("bad", type(e).__name__)
# expect:
# 7
# bad ValueError
# bad TypeError
