import json
from pathlib import Path

from src.validation.models import Provenance


def save_provenance(provenance: Provenance, path: str | Path) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        json.dumps(provenance.model_dump(), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
