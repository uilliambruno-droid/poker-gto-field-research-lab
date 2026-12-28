import random


def stratified_sample(rows: list[dict], strata_field: str, seed: int, limit: int) -> list[dict]:
    groups: dict[str, list[dict]] = {}
    for row in rows:
        key = str(row.get(strata_field, "desconhecida"))
        groups.setdefault(key, []).append(row)
    rng = random.Random(seed)
    per_group = max(1, limit // max(len(groups), 1))
    selected = []
    for group in groups.values():
        rng.shuffle(group)
        selected.extend(group[:per_group])
    rng.shuffle(selected)
    return selected[:limit]
