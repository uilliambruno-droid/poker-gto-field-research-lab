from typing import Any
from pydantic import BaseModel, ConfigDict, Field


class Provenance(BaseModel):
    model_config = ConfigDict(extra="forbid")
    source: str = "takara-ai/poker_hands"
    platform: str = "Hugging Face"
    version: str | None = None
    license: str | None = None
    split: str | None = None
    accessed_at: str | None = None
    filters: dict[str, Any] = Field(default_factory=dict)
    seed: int | None = None
    config_hash: str | None = None


class Sample(BaseModel):
    model_config = ConfigDict(extra="forbid")
    sample_id: str
    strata: list[str] = Field(min_length=1)
    requested_size: int = Field(ge=1)
    observed_size: int = Field(ge=0)
    seed: int
    config: dict[str, Any] = Field(default_factory=dict)
    provenance: Provenance


class RawRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")
    record_id: str
    dataset_id: str
    split_id: str | None = None
    split_index: int | None = Field(default=None, ge=0)
    payload_hash: str
    payload: dict[str, Any]
    parsing_state: str


class QualityDiagnostic(BaseModel):
    model_config = ConfigDict(extra="forbid")
    field_name: str
    total: int = Field(ge=0)
    nulls: int = Field(ge=0)
    unknown: int = Field(ge=0)
    incompatible: int = Field(ge=0)
    discarded: int = Field(ge=0)
    reason: str | None = None


class MetricResult(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str
    position: str | None = None
    sample_size: int = Field(ge=0)
    opportunities: int | None = Field(default=None, ge=0)
    denominator: int | None = Field(default=None, ge=0)
    percentage: float | None = Field(default=None, ge=0, le=100)
    state: str
    unavailable_reason: str | None = None
    discarded: int = Field(default=0, ge=0)
