def normalize_record(payload: dict) -> dict:
    return {
        "variant": payload.get("variant"),
        "game_type": payload.get("game_type") or payload.get("modality"),
        "players": payload.get("players") or payload.get("num_players"),
        "source": payload.get("source"),
        "actions": payload.get("actions") or payload.get("preflop_actions"),
        "stacks": payload.get("stacks"),
        "big_blind": payload.get("big_blind") or payload.get("bb"),
    }
