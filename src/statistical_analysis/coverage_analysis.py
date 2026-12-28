def field_coverage(records: list[dict]) -> dict:
    fields = set()
    for record in records:
        fields.update(record.keys())
    result = {}
    for field in sorted(fields):
        observed = sum(record.get(field) is not None for record in records)
        result[field] = {
            "observed": observed,
            "missing": len(records) - observed,
            "coverage": round(observed / len(records), 4) if records else 0,
        }
    return result
