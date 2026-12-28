import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    dataset_id: str = "takara-ai/poker_hands"
    viewer_url: str = "https://datasets-server.huggingface.co"
    batch_limit: int = 100
    request_timeout: float = 180.0
    data_dir: str = "data"

    @classmethod
    def from_env(cls) -> "Config":
        return cls(
            dataset_id=os.getenv("POKER_DATASET_ID", "takara-ai/poker_hands"),
            viewer_url=os.getenv(
                "HF_VIEWER_URL", "https://datasets-server.huggingface.co"
            ),
            batch_limit=min(int(os.getenv("POKER_BATCH_LIMIT", "100")), 100),
            request_timeout=float(os.getenv("POKER_REQUEST_TIMEOUT", "180")),
            data_dir=os.getenv("POKER_DATA_DIR", "data"),
        )
