import time
from functools import wraps

def spell_timer(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Casting {func.__name__}...")
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        elapsed = end - start
        print(f"Spell completed in {elapsed:.3f} seconds")
        return result

    return wrapper

def power_validator(min_power):

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            power = kwargs.get("power")
            if power is None:
                power = args[-1]
            if power >= min_power:
                return func(*args, **kwargs)
            return "Insufficient power for this spell"
        return wrapper
    return decorator

def retry_spell(max_attempts):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt < max_attempts:
                        print(
                            f"Spell failed, retrying... "
                            f"(attempt {attempt}/{max_attempts})"
                        )
            return (
                f"Spell casting failed after "
                f"{max_attempts} attempts"
            )
        return wrapper
    return decorator

class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        return len(name) >= 3 and all(
            char.isalpha() or char == " "
            for char in name
        )

    @power_validator(10)
    def cast_spell(
        self,
        spell_name: str,
        power: int
    ) -> str:

        return (
            f"Successfully cast {spell_name} "
            f"with {power} power"
        )

@spell_timer
def fireball():
    time.sleep(0.1)
    return "Fireball cast!"

@power_validator(10)
def fireball2(power):
    return f"Fireball with {power} power"

@retry_spell(2)
def unstable_spell():
    raise ValueError("Magic failed")

def main() -> None:
    print("Testing spell timer...")
    result = fireball()
    print("Result:", result)
    print("Testing power validator...")
    print(fireball2(15))
    print(fireball2(5))
    print("Testing retry spell...")
    print(unstable_spell())
    guild = MageGuild()
    print(guild.validate_mage_name("Merlin"))
    print(guild.validate_mage_name("Al"))
    print(guild.cast_spell("Lightning", 15))
    print(guild.cast_spell("Fireball", 5))

if __name__ == "__main__":
    main()
