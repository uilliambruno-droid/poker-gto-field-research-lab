from src.poker_metrics.metric_result import unavailable_metric


def test_ambiguous_metric_has_no_percentage():
    result = unavailable_metric("VPIP", 10, "Sequencia incompleta")
    assert result.percentage is None
    assert result.state == "NAO_DISPONÍVEL"
