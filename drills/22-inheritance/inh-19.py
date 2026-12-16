# id: inh-19
# title: typing.Protocol: structural typing
# section: 22-inheritance
# tags: Protocol, structural typing
# gotcha: A Protocol class needs no inheritance: any class with matching methods fits. Checked by tools, not at runtime.
# why: LLD interfaces without ABC, type hints in modern code
from typing import Protocol

class Speaker(Protocol):
    def speak(self) -> str: ...

class Dog:
    def speak(self) -> str:
        return "woof"

def talk(s: Speaker) -> str:
    return s.speak()

print(talk(Dog()))
# expect:
# woof
