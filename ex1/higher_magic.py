from collections.abc import Callable

def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} with {power} power"

def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"

def shield(target: str, power: int) -> str:
    return f"Shield protects {target}"

def enough_power(target: str, power: int) -> bool:
    return power >= 50

spells = [fireball, heal, shield]

def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(target, power):
        result1 = spell1(target, power)
        result2 = spell2(target, power)
        return (result1, result2)
    return combined

def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified(target, power) -> str:
        result = base_spell(target, power * multiplier)
        return (result)
    return amplified

def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def conditional_spell(target, power) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"
    return conditional_spell

def spell_sequence(spells: list[Callable]) -> Callable:
    def sequence_spell(target, power):
        results = []
        for spell in spells:
            result = spell(target, power)
            results.append(result)
        return results
    return sequence_spell

def main() -> None:
    combined = spell_combiner(fireball, heal)
    result = combined("Dragon", 50)
    print(result)
    mega_fireball = power_amplifier(fireball, 3)
    result = mega_fireball("Dragon", 50)
    print(result)
    safe_fireball = conditional_caster(enough_power, fireball)
    result = safe_fireball("Dragon", 49)
    print(result)
    combo = spell_sequence(spells)
    result = combo("Dragon", 50)
    print(result)

if __name__ == "__main__":
    main()
