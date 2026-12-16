# id: cls-22
# title: An instance's __dict__
# section: 19-classes
# tags: __dict__, attributes
# gotcha: __dict__ holds the instance attributes as a plain dict. Methods and class attributes live on the class.
# why: debugging "what is stored on this object", vars(obj)
class P:
    k = 1
    def __init__(self):
        self.x = 1
        self.y = 2

p = P()
print(p.__dict__)
print(vars(p) == p.__dict__, "k" in p.__dict__)
# expect:
# {'x': 1, 'y': 2}
# True False
