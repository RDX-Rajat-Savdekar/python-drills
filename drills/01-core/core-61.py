# id: core-61
# title: Implicit return is None
# section: 01-core
# tags: function, return, none
# gotcha: A function with no return statement returns None, so 'x = lst.append(1)' sets x to None.
# why: In-place problems, Merge Sorted Array, Reverse String
def hello():
    print("hi")

x = hello()
print(x)
lst = [1]
y = lst.append(2)
print(y, lst)
# expect:
# hi
# None
# None [1, 2]
