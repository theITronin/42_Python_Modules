import functools
import operator
from typing import Callable
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0
    dict_ops: dict[str, Callable[[int, int], int]] = {
        "add": operator.add,
        "multiply": operator.mul,
        "max": max,
        "min": min
    }
    if operation not in dict_ops:
        raise ValueError("Unknown spell type")
    return functools.reduce(dict_ops[operation], spells)


def partial_enchanter(
    base_enchantment: Callable[[int, str, str], str]
) -> dict[str, Callable[[str], str]]:
    fire_spell = functools.partial(base_enchantment, 50, "fire")
    ice_spell = functools.partial(base_enchantment, 50, "ice")
    lightning_spell = functools.partial(base_enchantment,
                                        50, "lightning")
    return {"fire_spell": fire_spell, "ice_spell": ice_spell,
            "lightning_spell": lightning_spell}


@functools.lru_cache()
def memoized_fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("n can not be negative")
    if n <= 1:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], Any]:
    @functools.singledispatch
    def dispatch(data: Any) -> Any:
        return "Unknown spell type"

    @dispatch.register(int)
    def _(spell: int) -> str:
        return f"{spell} damage"

    @dispatch.register(str)
    def _(spell: str) -> str:
        return spell

    @dispatch.register(list)
    def _(spell: list[Any]) -> str:
        return f"{len(spell)} spells"

    return dispatch


def main() -> None:
    print("Testing spell reducer...")
    spells = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(spells, 'add')}")
    print(f"Product: {spell_reducer(spells, 'multiply')}")
    print(f"Max: {spell_reducer(spells, 'max')}")

    print("\nTesting memoized fibonacci...")
    for n in (0,  1, 10, 15):
        print(f"Fib({n}): {memoized_fibonacci(n)}")

    print("\nTesting spell dispatcher...")
    dispatcher = spell_dispatcher()
    print(f"Damage spell: {dispatcher(42)}")
    print(f"Enchantment: {dispatcher('fireball')}")
    print(f"Multi-cast: {dispatcher([1, 2, 3])}")
    print(dispatcher(1.1))

    print("\nTesting partial enchanter...")

    def enchantment(power: int, element: str, target: str) -> str:
        return f"{element} hits {target} with {power}"
    enchantments = partial_enchanter(enchantment)
    print({enchantments['fire_spell']("Dragon")})
    print({enchantments['ice_spell']("Dragon")})
    print({enchantments['lightning_spell']("Dragon")})


if __name__ == "__main__":
    main()
