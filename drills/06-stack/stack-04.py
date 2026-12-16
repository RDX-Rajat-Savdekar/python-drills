# id: stack-04
# title: Match brackets with a dict
# section: 06-stack
# tags: dict, valid parentheses
# gotcha: Key the dict by the CLOSING bracket, so a closer looks up the opener it must match.
# why: valid parentheses, minimum remove to make valid
s = "({[]})"
pairs = {")": "(", "]": "[", "}": "{"}
stack = []
for ch in s:
    if ch in pairs:
        if not stack or stack.pop() != pairs[ch]:
            print(False); break
    else:
        stack.append(ch)
else:
    print(not stack)
# expect:
# True
