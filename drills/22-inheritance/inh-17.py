# id: inh-17
# title: Duck typing: no shared base needed
# section: 22-inheritance
# tags: duck typing
# gotcha: Python only checks that the method exists when it is called. The class hierarchy does not matter.
# why: LLD flexibility, plug-in objects, test fakes
class Duck:
    def speak(self): return "quack"
class Robot:
    def speak(self): return "beep"

for x in [Duck(), Robot()]:
    print(x.speak())
# expect:
# quack
# beep
