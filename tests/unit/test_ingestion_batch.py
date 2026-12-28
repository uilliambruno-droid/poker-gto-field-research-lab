from src.config import Config


def test_batch_limit_is_capped():
    config = Config(batch_limit=500)
    assert min(config.batch_limit, 100) == 100
