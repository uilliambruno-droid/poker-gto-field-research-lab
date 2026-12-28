def apply_filters(
    records: list[dict],
    variant: str | None = None,
    player_count: int | None = None,
    position: str | None = None,
    source: str | None = None,
    blind: float | None = None,
    effective_stack_bb: float | None = None,
) -> list[dict]:
    result = records
    if variant:
        result = [row for row in result if row.get("variant") == variant]
    if player_count:
        result = [row for row in result if row.get("players") == player_count]
    if position:
        result = [row for row in result if row.get("position") == position]
    if source:
        result = [row for row in result if row.get("source") == source]
    if blind is not None:
        result = [row for row in result if row.get("big_blind") == blind]
    if effective_stack_bb is not None:
        result = [
            row for row in result
            if row.get("effective_stack_bb") is not None
            and row["effective_stack_bb"] >= effective_stack_bb
        ]
    return result
