# id: inh-21
# title: Composition over inheritance
# section: 22-inheritance
# tags: composition, has-a, delegation
# gotcha: Prefer has-a over is-a: hold another object in an attribute and delegate to it, instead of subclassing.
# why: ParkingLot has Levels, Library has Books, LLD design rules
class Engine:
    def start(self): return "vroom"
class Car:
    def __init__(self):
        self.engine = Engine()
    def start(self):
        return self.engine.start()

print(Car().start())
# expect:
# vroom
