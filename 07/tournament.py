from ex0 import Creature, FlameFactory, AquaFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import (NormalStrategy, AggressiveStrategy,
                 DefensiveStrategy, BattleStrategy, ClassError)


def battle(tournament: list[tuple[Creature, BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(tournament)} opponents involved")
    i = 0
    for i, (fighterA, stratA) in enumerate(tournament):
        for fighterB, stratB in tournament[i + 1:]:
            print("\n* Battle *")
            try:
                print(f"{fighterA.describe()}")
                print(" vs.")
                print(f"{fighterB.describe()}")
                print(" now fight!")
                stratA.act(fighterA)
                stratB.act(fighterB)
            except ClassError as error:
                print(f"Battle error, aborting tournament: {error}")
                return


def main() -> None:
    fact_aqua = AquaFactory()
    fact_flam = FlameFactory()
    fact_heal = HealingCreatureFactory()
    fact_tran = TransformCreatureFactory()

    aqua_b = fact_aqua.create_base()
    flam_b = fact_flam.create_base()
    heal_b = fact_heal.create_base()
    tran_b = fact_tran.create_base()

    nor_s = NormalStrategy()
    agg_s = AggressiveStrategy()
    def_s = DefensiveStrategy()

    t1: list[tuple[Creature, BattleStrategy]] = [(flam_b, nor_s),
                                                 (heal_b, def_s)]
    print("Tournament 0 (basic)")
    print(" [ (Flameling+Normal), (Healing+Defensive) ]")
    battle(t1)

    t2: list[tuple[Creature, BattleStrategy]] = [(flam_b, agg_s),
                                                 (heal_b, def_s)]
    print("\nTournament 1 (error)")
    print(" [ (Flameling+Aggressive), (Healing+Defensive) ]")
    battle(t2)
    t3: list[tuple[Creature, BattleStrategy]] = [(aqua_b, nor_s),
                                                 (heal_b, def_s),
                                                 (tran_b, agg_s)]
    print("\nTournament 2 (multiple)")
    print(" [ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    battle(t3)


if __name__ == "__main__":
    main()
