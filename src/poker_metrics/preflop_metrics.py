from src.poker_metrics.metric_result import unavailable_metric


METRICS = ("RFI", "VPIP", "PFR", "LIMP", "3-BET", "FOLD_TO_3BET")


def calculate_preflop_metrics(records: list[dict], position: str | None = None) -> list:
    return [
        unavailable_metric(
            metric, len(records),
            "Validação das sequências pré-flop e oportunidades ainda não implementada",
        )
        for metric in METRICS
    ]
