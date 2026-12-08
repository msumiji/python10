artifacts = [
    {"name": "Magic Sword", "power": 80, "type": "weapon"},
    {"name": "Fire Staff", "power": 100, "type": "staff"},
    {"name": "Magic Shield", "power": 60, "type": "armor"}
]

mages = [
    {"name": "Alice", "power": 80, "element": "fire"},
    {"name": "Bob", "power": 101, "element": "water"},
    {"name": "Charlie", "power": 60, "element": "earth"}
]

spells = ["fireball", "heal", "shield"]

def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    result = sorted(artifacts, key=lambda x: x["power"], reverse=True)
    return(result)

def power_filter(mages: list[dict], min_power: int) -> list[dict]:
	result = list(filter(lambda x: x["power"] >= min_power, mages))
	return(result)

def spell_transformer(spells: list[str]) -> list[str]:
    result = list(map(lambda x: "* " + x + " *", spells))
    return(result)

def mage_stats(mages: list[dict]) -> dict:
    max_power = max(mages, key=lambda x: x["power"])["power"]
    min_power = min(mages, key=lambda x: x["power"])["power"]
    avg_power = round(
        sum(map(lambda x: x["power"], mages)) / len(mages),
        2
    )
    return({'max_power': max_power, 'min_power': min_power, 'avg_power': avg_power})

def main() -> None:
    test1 = artifact_sorter(artifacts)
    print(test1)
    test2 = power_filter(mages, 90)
    print(test2)
    test3 = spell_transformer(spells)
    print(test3)
    test4 = mage_stats(mages)
    print(test4)

if __name__ == "__main__":
    main()
