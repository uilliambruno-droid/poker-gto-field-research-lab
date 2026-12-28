from hashlib import sha256

from src.validation.models import RawRecord


def parse_raw_record(dataset_id: str, payload: dict, split_id: str | None, index: int | None) -> RawRecord:
    payload_hash = sha256(
        repr(sorted(payload.items())).encode("utf-8")
    ).hexdigest()
    return RawRecord(
        record_id=f"{dataset_id}:{split_id}:{index}",
        dataset_id=dataset_id,
        split_id=split_id,
        split_index=index,
        payload_hash=payload_hash,
        payload=payload,
        parsing_state="PRESERVADO",
    )
