# id: inh-22
# title: Swapping behaviour by composition
# section: 22-inheritance
# tags: composition, strategy
# gotcha: Passing a strategy object in lets you swap behaviour at runtime. Subclassing fixes it at class definition.
# why: strategy pattern: pricing, payment, sorting policies
class Flat:
    def price(self, n): return n
class Half:
    def price(self, n): return n // 2

class Cart:
    def __init__(self, pricing):
        self.pricing = pricing
    def total(self, n):
        return self.pricing.price(n)

print(Cart(Flat()).total(10), Cart(Half()).total(10))
# expect:
# 10 5
