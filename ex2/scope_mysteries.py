from collections.abc import Callable

def mage_counter() -> Callable:
    count = 0
    def counter():
        nonlocal count
        count += 1
        return count
    return counter

def spell_accumulator(initial_power: int) -> Callable:
    power = initial_power
    def counter(plus_power: int):
        nonlocal power
        power += plus_power
        return power
    return counter

def enchantment_factory(enchantment_type: str) -> Callable:
    def enchant(item: str) -> str:
        return f"{enchantment_type} {item}"
    return enchant

def memory_vault() -> dict[str, Callable]:
    memory = {}

    def store(key, value):
        memory[key] = value

    def recall(key):
        return memory.get(key, "Memory not found")

    return {
        "store": store,
        "recall": recall
    }

def main() -> None:
    mage = mage_counter()
    for i in range(5):
        x = mage()
    print(x)
    mage = spell_accumulator(100)
    x = mage(20)
    print(x)
    fire_enchant = enchantment_factory("Flaming")
    print(fire_enchant("Sword"))
    vault = memory_vault()
    vault["store"]("secret", 42)
    print(vault["recall"]("secret"))
    print(vault["recall"]("unknown"))

if __name__ == "__main__":
    main()
