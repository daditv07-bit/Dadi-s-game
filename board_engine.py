SAFE_TILES = {0, 8, 13, 21, 26, 34, 39, 47}
BOARD_LEN = 52


def can_move(token_pos: int, steps: int, home_stretch_left: int) -> bool:
    if token_pos == -1:
        return steps == 6
    if home_stretch_left > 0:
        return steps <= home_stretch_left
    return True


def next_position(token_pos: int, steps: int) -> int:
    if token_pos == -1 and steps == 6:
        return 0
    return (token_pos + steps) % BOARD_LEN


def resolve_capture(mover_player_id: int, target_pos: int, tokens: list[dict]) -> dict:
    captured = []
    if target_pos in SAFE_TILES or target_pos < 0:
        return {"captured": captured, "bonus_roll": False}

    for token in tokens:
        if (
            token["player"] != mover_player_id
            and not token["in_home_stretch"]
            and token["pos"] == target_pos
        ):
            token["pos"] = -1
            captured.append(token["id"])

    return {
        "captured": captured,
        "bonus_roll": len(captured) > 0,
    }
