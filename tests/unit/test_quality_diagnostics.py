from src.reporting.quality_diagnostics import quality_diagnostic


def test_quality_diagnostic_counts_missing_values():
    diagnostic = quality_diagnostic("position", [{"position": "UTG"}, {"position": None}])
    assert diagnostic.nulls == 1
