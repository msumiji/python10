from functools import reduce, partial, lru_cache, singledispatch
from operator import add, mul
from collections.abc import Callable
from typing import Any


def base_enchantment(
    power: int,
    element: str,
    target: str
) -> str:
    return f"{element} enchantment with {power} power on {target}"

def spell_reducer(spells: list[int], operation: str) -> int:
    if operation == "add":
        return reduce(add, spells)
    if operation == "multiply":
        return reduce(mul, spells)
    if operation == "max":
        return reduce(max, spells)
    if operation == "min":
        return reduce(min, spells)

def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    fire_enchantment = partial(
        base_enchantment,
        power=50,
        element="fire"
    )
    ice_enchantment = partial(
        base_enchantment,
        power=50,
        element="ice"
    )
    lightning_enchantment = partial(
        base_enchantment,
        power=50,
        element="lightning"
    )
    return {
        "fire": fire_enchantment,
        "ice": ice_enchantment,
        "lightning": lightning_enchantment
    }

@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n == 0:
        return 0
    if n == 1:
        return 1
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)

def spell_dispatcher() -> Callable[[Any], str]:
    @singledispatch
    def dispatcher(spell: Any) -> str:
        return "Unknown spell type"

    @dispatcher.register
    def _(spell: int) -> str:
        return f"{spell} damage"

    @dispatcher.register
    def _(spell: str) -> str:
        return spell

    @dispatcher.register
    def _(spell: list) -> str:
        return f"{len(spell)} spells"

    return dispatcher

def main() -> None:
    spells = [10, 20, 30, 40]
    x = spell_reducer(spells, "min")
    print(x)
    enchantments = partial_enchanter(base_enchantment)
    print(enchantments["fire"](target="Dragon"))
    print(enchantments["ice"](target="Dragon"))
    print(enchantments["lightning"](target="Dragon"))
    print(memoized_fibonacci(7))
    spell = spell_dispatcher()
    print("Damage spell:", spell(42))
    print("Enchantment:", spell("fireball"))
    print("Multi-cast:", spell(["fire", "ice", "lightning"]))
    print(spell(3.14))

if __name__ == "__main__":
    main()
