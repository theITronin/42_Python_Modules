from typing import Callable


def spell_combiner(
    spell1: Callable[[str, int], str],
    spell2: Callable[[str, int], str]
) -> Callable[[str, int], tuple[str, str]]:
    def combined_spell(target: str, power: int) -> tuple[str, str]:
        return (spell1(target, power), spell2(target, power))
    return combined_spell


def power_amplifier(
    base_spell: Callable[[str, int], str],
    multiplier: int
) -> Callable[[str, int], str]:
    def power_multiplier(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return power_multiplier


def conditional_caster(
    condition: Callable[[str, int], bool],
    spell: Callable[[str, int], str]
) -> Callable[[str, int], str]:
    def check_spell(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        else:
            return "Spell fizzled"
    return check_spell


def spell_sequence(
    spells: list[Callable[[str, int], str]]
) -> Callable[[str, int], list[str]]:
    def spell_results(target: str, power: int) -> list[str]:
        return [spell(target, power) for spell in spells]
    return spell_results


def main() -> None:
    def fireball(target: str, power: int) -> str:
        return f"Fireball hits {target}"

    def heals(target: str, power: int) -> str:
        return f"Heals {target}"

    def fpower(target: str, power: int) -> str:
        return f"{power}"

    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heals)
    result = combined('Dragon', 20)
    print(f"Combined spell result: {result[0]}, {result[1]}")

    print("\nTesting power amplifier...")
    multiplied = power_amplifier(fpower, 3)
    print(f"Original: {fpower('Dragon', 10)},"
          f" Amplified: {multiplied('Dragon', 10)}")

    print("\nTesting conditional caster...")
    spell_checked = conditional_caster(
        lambda target, power: power >= 10, fireball
    )
    print("Not valid: {spell_checked('Dragon', 5)},"
          f" Valid: {spell_checked('Dragon', 15)}")

    print("\nTesting spell sequence...")
    sequence = spell_sequence([fireball, heals, fpower])
    print(sequence("Dragon", 30))


if __name__ == "__main__":
    main()
