from src.poker_metrics.effective_stack import effective_stack_bb


def test_effective_stack_uses_smallest_stack():
    assert effective_stack_bb([100, 40, 120], 2) == 20


def test_effective_stack_requires_observed_inputs():
    assert effective_stack_bb([100], None) is None
