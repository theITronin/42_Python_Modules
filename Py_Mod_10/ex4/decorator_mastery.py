from typing import Callable
from typing import Any
from functools import wraps
import time


def spell_timer(func: Callable[[int, str], str]) -> Callable[[int, str], str]:
    @wraps(func)
    def wrapper(power: int, name: str) -> str:
        print(f"Casting {func.__name__}...")
        start = time.time()
        result = func(power, name)
        end = time.time()
        print(f"Spell completed in {(end - start):.3f} seconds")
        return result
    return wrapper


def power_validator(min_power: int) -> Callable[
    [Callable[..., str]], Callable[..., str]
]:
    def decorator(func: Callable[..., str]) -> Callable[
        ..., str
    ]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> str:
            if isinstance(args[0], int):
                power = args[0]
            else:
                power = args[-1]
            if min_power > power:
                return "Insufficient power for this spell"
            else:
                return func(*args, **kwargs)
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> Callable[
    [Callable[[int, str], str]], Callable[[int, str], str]
]:
    def decorator(func: Callable[[int, str], str]) -> Callable[
        [int, str], str
    ]:
        @wraps(func)
        def wrapper(power: int, name: str) -> str:
            for i in range(1, max_attempts):
                try:
                    return func(power, name)
                except Exception:
                    print("Spell failed, retrying... "
                          f"(attempt {i}/{max_attempts})")
            return f"Spell casting failed after {max_attempts} attempts"
        return wrapper
    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        return (
            len(name) >= 3
            and all(c.isalpha() or c.isspace() for c in name)
        )

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


def main() -> None:
    print("Testing spell timer...")

    @spell_timer
    def fireball(power: int, name: str) -> str:
        time.sleep(0.5)
        return f"{name} hits {power}"
    print(f"Result: {fireball(30, 'fireball')}")

    print("\nTesting retrying spell...")

    @retry_spell(3)
    def iceball(power: int, name: str) -> str:
        raise Exception

    @retry_spell(3)
    def fire(power: int, name: str) -> str:
        return f"{name} hits {power}"
    print(iceball(10, "iceball"))
    print(fire(30, "fireball"))

    print("\nTesting power validator...")

    @power_validator(10)
    def light(name: str, power: int) -> str:
        return f"{name} hits {power}"
    print(light("light", 5))
    print(light("light", 15))

    print("\nTesting MageGuild...")
    mageguild = MageGuild()
    print(mageguild.validate_mage_name("fire"))
    print(mageguild.validate_mage_name("f "))
    print(mageguild.cast_spell("Lighting", 15))
    print(mageguild.cast_spell("Lighting", 5))


if __name__ == "__main__":
    main()
