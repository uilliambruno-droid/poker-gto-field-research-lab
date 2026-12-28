def group_by_position(records: list[dict]) -> dict[str, list[dict]]:
    result: dict[str, list[dict]] = {}
    for record in records:
        position = str(record.get("position") or "NAO_IDENTIFICADA")
        result.setdefault(position, []).append(record)
    return result
