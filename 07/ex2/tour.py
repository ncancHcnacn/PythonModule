from abc import ABC, abstractmethod
from ex0 import Creature
from ex1 import HealCapability, TransformCapability


class ClassError(Exception):
    pass


class BattleStrategy(ABC):
    @abstractmethod
    def act(self, creature: Creature) -> None:
        pass

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass


class NormalStrategy(BattleStrategy):
    def act(self, creature: Creature) -> None:
        print(f"{creature.attack()}")

    def is_valid(self, creature: Creature) -> bool:
        return True


class AggressiveStrategy(BattleStrategy):
    def act(self, creature: Creature) -> None:
        if not isinstance(creature, TransformCapability):
            raise ClassError(f"Invalid Creature '{creature._name}'"
                             " for this agressive strategy")
        print(f"{creature.transform()}")
        print(f"{creature.attack()}")
        print(f"{creature.revert()}")

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)


class DefensiveStrategy(BattleStrategy):
    def act(self, creature: Creature) -> None:
        if not isinstance(creature, HealCapability):
            raise ClassError(f"Invalid Creature '{creature._name}'"
                             " for this defensive strategy")
        print(f"{creature.attack()}")
        print(f"{creature.heal()}")

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, HealCapability)
