# id: dc-02
# title: Field defaults
# section: 23-dataclass-enum-typing
# tags: dataclass, default
# gotcha: Fields with defaults must come after fields without; a default makes the argument optional.
# why: Task(name, done=False), Node(val, next=None)
from dataclasses import dataclass

@dataclass
class Task:
    name: str
    done: bool = False
    retries: int = 3

print(Task("a"))
print(Task("b", True), Task("c", retries=0))
# expect:
# Task(name='a', done=False, retries=3)
# Task(name='b', done=True, retries=3) Task(name='c', done=False, retries=0)
