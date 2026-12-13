from ex1 import HealingCreatureFactory, TransformCreatureFactory


def display_healing(factory: HealingCreatureFactory) -> None:
    base = factory.create_base()
    evolved = factory.create_evolved()

    print("Testing Creature with healing capability")
    print(" base:")
    print(f"{base.describe()}")
    print(f"{base.attack()}")
    print(f"{base.heal()}")
    print(" evolved:")
    print(f"{evolved.describe()}")
    print(f"{evolved.attack()}")
    print(f"{evolved.heal()}\n")


def display_transforming(factory: TransformCreatureFactory) -> None:
    base = factory.create_base()
    evolved = factory.create_evolved()

    print("Testing Creature with transform capability")
    print(" base:")
    print(f"{base.describe()}")
    print(f"{base.attack()}")
    print(f"{base.transform()}")
    print(f"{base.attack()}")
    print(f"{base.revert()}")
    print(" evolved:")
    print(f"{evolved.describe()}")
    print(f"{evolved.attack()}")
    print(f"{evolved.transform()}")
    print(f"{evolved.attack()}")
    print(f"{evolved.revert()}")


def main() -> None:
    heal_factory = HealingCreatureFactory()
    transform_factory = TransformCreatureFactory()

    display_healing(heal_factory)
    display_transforming(transform_factory)


if __name__ == "__main__":
    main()
