def is_unambiguous_cash_game(payload: dict) -> bool:
    value = str(payload.get("game_type") or payload.get("modality") or "").lower()
    return value in {"cash", "cash_game", "ring", "cashgame"}
