def effective_stack_bb(stacks: list[float] | None, big_blind: float | None) -> float | None:
    if not stacks or big_blind is None or big_blind <= 0:
        return None
    valid = [float(stack) for stack in stacks if stack is not None and float(stack) >= 0]
    if not valid:
        return None
    return min(valid) / float(big_blind)
