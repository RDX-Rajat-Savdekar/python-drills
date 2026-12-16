# id: str-13
# title: startswith and endswith
# section: 02-strings
# tags: str, startswith, endswith, tuple
# gotcha: startswith and endswith accept a tuple of options, which replaces a chain of ors.
# why: longest common prefix, word pattern, valid word abbreviation
w = "interview"
print(w.startswith("inter"), w.endswith("view"), w.startswith("view"))
print(w.startswith(("x", "int")))
print(w.startswith("ter", 2))
# expect:
# True True False
# True
# True
