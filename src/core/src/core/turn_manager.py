MAX_CONSECUTIVE_SIXES = 3


def next_turn_state(
    current_player: int,
    num_players: int,
    rolled_value: int,
    consecutive_sixes: int,
    captured_opponent: bool,
) -> dict:
    if rolled_value == 6:
        new_sixes = consecutive_sixes + 1
        if new_sixes >= MAX_CONSECUTIVE_SIXES:
            return {
                "next_player": (current_player + 1) % num_players,
                "consecutive_sixes": 0,
                "forfeit_move": True,
                "extra_roll": False,
            }
        return {
            "next_player": current_player,
            "consecutive_sixes": new_sixes,
            "forfeit_move": False,
            "extra_roll": True,
        }

    if captured_opponent:
        return {
            "next_player": current_player,
            "consecutive_sixes": 0,
            "forfeit_move": False,
            "extra_roll": True,
        }

    return {
        "next_player": (current_player + 1) % num_players,
        "consecutive_sixes": 0,
        "forfeit_move": False,
        "extra_roll": False,
    }
