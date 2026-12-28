from src.dataset_connection.viewer_api import ViewerApi


def read_batch(api: ViewerApi, split: str = "train", offset: int = 0, length: int = 100) -> dict:
    return api.first_rows(split=split, offset=offset, length=length).data
