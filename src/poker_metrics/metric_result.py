from src.validation.models import MetricResult


def unavailable_metric(name: str, sample_size: int, reason: str, discarded: int = 0) -> MetricResult:
    return MetricResult(
        name=name,
        sample_size=sample_size,
        opportunities=None,
        denominator=None,
        percentage=None,
        state="NAO_DISPONÍVEL",
        unavailable_reason=reason,
        discarded=discarded,
    )


def available_metric(name: str, position: str | None, sample_size: int,
                     opportunities: int, numerator: int, discarded: int = 0) -> MetricResult:
    if opportunities <= 0:
        return unavailable_metric(name, sample_size, "Nenhuma oportunidade identificavel", discarded)
    return MetricResult(
        name=name,
        position=position,
        sample_size=sample_size,
        opportunities=opportunities,
        denominator=opportunities,
        percentage=round(100 * numerator / opportunities, 2),
        state="DISPONÍVEL",
        discarded=discarded,
    )
