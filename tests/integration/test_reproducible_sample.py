from src.ingestion.stratified_sampler import stratified_sample


def test_stratified_sample_is_reproducible():
    rows = [{"variant": "NLHE", "id": i} for i in range(20)]
    first = stratified_sample(rows, "variant", 42, 10)
    second = stratified_sample(rows, "variant", 42, 10)
    assert first == second
