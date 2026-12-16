# id: gen-34
# title: finally runs on return
# section: 24-iter-gen-ctx
# tags: finally, return
# gotcha: finally runs even when the try block returns; a return inside finally overrides it.
# why: release lock in finally, tricky predict-output
def f():
    try:
        return "try"
    finally:
        print("finally")

print(f())
# expect:
# finally
# try
