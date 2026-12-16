# id: gen-23
# title: try/except/else/finally order
# section: 24-iter-gen-ctx
# tags: try, except, else, finally
# gotcha: else runs only if no exception occurred; finally always runs last.
# why: predict-the-output questions on error flow
def run(x):
    try:
        r = 10 // x
    except ZeroDivisionError:
        print("except")
    else:
        print("else", r)
    finally:
        print("finally")

run(5)
run(0)
# expect:
# else 2
# finally
# except
# finally
