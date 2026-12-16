# id: hash-13
# title: Dict comprehension
# section: 04-hashing
# tags: dict, comprehension, enumerate, zip
# gotcha: {k: v for ...} builds a dict; later duplicates of a key overwrite earlier ones.
# why: two sum, index map, word pattern, build lookup tables
nums = [5, 7, 5]
print({x: i for i, x in enumerate(nums)})
print({c: ord(c) - 96 for c in "abc"})
print(dict(zip("ab", [1, 2])))
print({v: k for k, v in {"a": 1, "b": 2}.items()})
# expect:
# {5: 2, 7: 1}
# {'a': 1, 'b': 2, 'c': 3}
# {'a': 1, 'b': 2}
# {1: 'a', 2: 'b'}
