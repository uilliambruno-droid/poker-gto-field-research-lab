from datetime import datetime, timezone
from hashlib import sha256

from src.validation.models import Provenance


def build_provenance(
    source: str,
    version: str | None,
    license_name: str | None,
    filters: dict,
    seed: int | None,
) -> Provenance:
    canonical = f"{source}|{version}|{license_name}|{filters}|{seed}"
    config_hash = sha256(canonical.encode("utf-8")).hexdigest()
    return Provenance(
        source=source,
        version=version,
        license=license_name,
        filters=filters,
        seed=seed,
        config_hash=config_hash,
        accessed_at=datetime.now(timezone.utc).isoformat(),
    )
