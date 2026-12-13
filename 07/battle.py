from ex0 import Creature, CreatureFactory, FlameFactory, AquaFactory


def factory_checker(factory: CreatureFactory) -> None:
    b = factory.create_base()
    e = factory.create_evolved()
    print("Testing factory")
    print(f"{b.describe()}")
    print(f"{b.attack()}")
    print(f"{e.describe()}")
    print(f"{e.attack()}\n")


def creature_fight(fA: Creature, fB: Creature) -> None:
    print("Testing battle")
    print(f"{fA.describe()}")
    print(" vs.")
    print(f"{fB.describe()}")
    print(" fight!")
    print(f"{fA.attack()}")
    print(f"{fB.attack()}")


def main() -> None:
    flame_factory = FlameFactory()
    aqua_factory = AquaFactory()

    factory_checker(flame_factory)
    factory_checker(aqua_factory)

    creature_fight(flame_factory.create_base(), aqua_factory.create_base())


if __name__ == "__main__":
    main()
