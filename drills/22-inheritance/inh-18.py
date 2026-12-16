# id: inh-18
# title: Duck typing fails at call time
# section: 22-inheritance
# tags: duck typing, AttributeError
# gotcha: A missing method is discovered at call time as AttributeError, not when the object is passed in.
# why: debugging, why ABC and Protocol exist
class Cat:
    pass

try:
    Cat().speak()
except AttributeError as e:
    print("AttributeError", e)
# expect:
# AttributeError 'Cat' object has no attribute 'speak'
