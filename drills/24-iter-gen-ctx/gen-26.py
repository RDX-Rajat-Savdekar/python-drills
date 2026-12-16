# id: gen-26
# title: Custom exception with extra data
# section: 24-iter-gen-ctx
# tags: custom exception, __init__, super
# gotcha: Call super().__init__(message) in a custom __init__ so str(e) still works.
# why: carrying amount/item id in an error
class OutOfStock(Exception):
    def __init__(self, item):
        super().__init__(f"{item} sold out")
        self.item = item

try:
    raise OutOfStock("pen")
except OutOfStock as e:
    print(e, "|", e.item)
# expect:
# pen sold out | pen
