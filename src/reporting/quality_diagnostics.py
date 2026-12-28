from src.validation.models import QualityDiagnostic


def quality_diagnostic(field_name: str, records: list[dict]) -> QualityDiagnostic:
    total = len(records)
    nulls = sum(record.get(field_name) is None for record in records)
    unknown = sum(
        isinstance(record.get(field_name), str)
        and not record.get(field_name).strip()
        for record in records
    )
    incompatible = sum(
        field_name in record
        and not isinstance(record.get(field_name), (str, int, float, bool, list, dict))
        for record in records
    )
    discarded = nulls + unknown + incompatible
    return QualityDiagnostic(
        field_name=field_name,
        total=total,
        nulls=nulls,
        unknown=unknown,
        incompatible=incompatible,
        discarded=min(discarded, total),
    )
