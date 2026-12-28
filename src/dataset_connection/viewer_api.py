from dataclasses import dataclass
from urllib.parse import quote

import httpx

from src.config import Config


@dataclass
class ViewerResult:
    data: dict
    source_url: str


class ViewerApiError(RuntimeError):
    pass


class ViewerApi:
    def __init__(self, config: Config | None = None):
        self.config = config or Config.from_env()

    def _get(self, url: str, params: dict | None = None) -> ViewerResult:
        request_url = str(httpx.URL(url, params=params))
        try:
            response = httpx.get(request_url, timeout=self.config.request_timeout)
            response.raise_for_status()
            payload = response.json()
        except (httpx.HTTPError, ValueError) as exc:
            raise ViewerApiError(f"Falha ao consultar {request_url}: {exc}") from exc
        if not isinstance(payload, dict):
            raise ViewerApiError(f"Resposta inválida de {request_url}: esperado um objeto JSON.")
        return ViewerResult(payload, request_url)

    def metadata(self) -> ViewerResult:
        dataset = quote(self.config.dataset_id, safe="/")
        return self._get(f"https://huggingface.co/api/datasets/{dataset}")

    def splits(self) -> ViewerResult:
        return self._get(
            f"{self.config.viewer_url}/splits",
            {"dataset": self.config.dataset_id},
        )

    def first_rows(
        self, split: str = "train", offset: int = 0, length: int = 100,
        config_name: str = "default",
    ) -> ViewerResult:
        limit = min(self.config.batch_limit, 100)
        if limit < 1 or not 1 <= length <= limit or offset < 0:
            raise ValueError(f"O lote deve ter entre 1 e {limit} registros e offset não negativo.")
        result = self._get(
            f"{self.config.viewer_url}/rows",
            {
                "dataset": self.config.dataset_id,
                "config": config_name,
                "split": split,
                "offset": offset,
                "length": length,
            },
        )
        rows = result.data.get("rows")
        if (
            not isinstance(rows, list)
            or len(rows) > length
            or any(
                not isinstance(item, dict)
                or not isinstance(item.get("row_idx"), int)
                or not isinstance(item.get("row"), dict)
                or not isinstance(item.get("truncated_cells"), list)
                for item in rows
            )
        ):
            raise ViewerApiError("Resposta inválida do Dataset Viewer: registros ausentes ou malformados.")
        return result

    def parquet(self) -> ViewerResult:
        return self._get(
            f"{self.config.viewer_url}/parquet",
            {"dataset": self.config.dataset_id},
        )
