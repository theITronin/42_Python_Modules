from abc import ABC, abstractmethod
from .creature import Creature

class TransformCapability(ABC):
    def __init__(self) -> None:
        self.transformed = False
    
    @abstractmethod 
    def transform(self) -> str:
        ...

    @abstractmethod
    def revert(self) -> str:
        ...

class Shiftling(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__("Shiftling", "Normal")
        TransformCapability.__init__(self)

    def transform(self) -> str:
        self.transformed = True
        return f"{self.name} shifts into a sharper form!"

    def revert(self) -> str:
        self.transformed = False
        return f"{self.name} returns to normal."

    def attack(self) -> str:
        if self.transformed == True:
            return f"{self.name} performs a boosted strike!"
        return f"{self.name} attacks normally."

class Morphagon(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__("Morphagon", "Normal/Dragon")
        TransformCapability.__init__(self)

    def transform(self) -> str:
        self.transformed = True
        return f"{self.name} morphs into a dragonic battle form!"

    def revert(self) -> str:
        self.transformed = False
        return f"{self.name} Morphagon stabilizes its form."

    def attack(self) -> str:
        if self.transformed == True:
            return f"{self.name} unleashes a devastating morph strike!"
        return f"{self.name} attacks normally."
