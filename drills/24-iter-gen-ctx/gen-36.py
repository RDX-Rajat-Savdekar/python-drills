# id: gen-36
# title: finally runs when exception is uncaught
# section: 24-iter-gen-ctx
# tags: finally, exception propagation
# gotcha: finally runs while the exception travels up; the outer except still sees it afterwards.
# why: lock release on error
def work():
    try:
        raise RuntimeError("fail")
    finally:
        print("cleanup")

try:
    work()
except RuntimeError as e:
    print("caught", e)
# expect:
# cleanup
# caught fail
