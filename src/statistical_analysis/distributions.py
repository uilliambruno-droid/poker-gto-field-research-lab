from statistics import mean, median, pstdev


def summarize(values: list[float]) -> dict:
    valid = [float(value) for value in values if value is not None]
    if not valid:
        return {"count": 0, "mean": None, "median": None, "variability": None}
    return {
        "count": len(valid),
        "mean": mean(valid),
        "median": median(valid),
        "variability": pstdev(valid),
    }
