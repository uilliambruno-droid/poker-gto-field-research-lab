from src.interface.filters import apply_filters


def test_effective_stack_filter_has_no_100_bb_limit():
    records = [{"effective_stack_bb": 120.0}, {"effective_stack_bb": 80.0}]
    assert len(apply_filters(records, effective_stack_bb=100)) == 1
