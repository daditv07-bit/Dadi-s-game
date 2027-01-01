from core.board_engine import SAFE_TILES, can_move, next_position, resolve_capture


def test_can_move_from_base_requires_six():
    assert can_move(-1, 5, 0) is False
    assert can_move(-1, 6, 0) is True


def test_next_position_wraps_board():
    assert next_position(-1, 6) == 0
    assert next_position(50, 4) == 2


def test_capture_opponent_on_unsafe_tile():
    tokens = [
        {"id": "r1", "player": 0, "pos": 14, "in_home_stretch": False},
        {"id": "b1", "player": 1, "pos": 14, "in_home_stretch": False},
    ]
    result = resolve_capture(mover_player_id=0, target_pos=14, tokens=tokens)
    assert result["captured"] == ["b1"]
    assert result["bonus_roll"] is True
    assert tokens[1]["pos"] == -1


def test_no_capture_on_safe_tile():
    safe_tile = next(iter(SAFE_TILES))
    tokens = [
        {"id": "r1", "player": 0, "pos": safe_tile, "in_home_stretch": False},
        {"id": "g1", "player": 2, "pos": safe_tile, "in_home_stretch": False},
    ]
    result = resolve_capture(mover_player_id=0, target_pos=safe_tile, tokens=tokens)
    assert result["captured"] == []
    assert result["bonus_roll"] is False
    assert tokens[1]["pos"] == safe_tile


def test_no_capture_in_home_stretch():
    tokens = [
        {"id": "r1", "player": 0, "pos": 3, "in_home_stretch": True},
        {"id": "y1", "player": 3, "pos": 3, "in_home_stretch": True},
    ]
    result = resolve_capture(mover_player_id=0, target_pos=3, tokens=tokens)
    assert result["captured"] == []
    assert result["bonus_roll"] is False
    assert tokens[1]["pos"] == 3


def test_no_capture_own_token():
    tokens = [
        {"id": "r1", "player": 0, "pos": 17, "in_home_stretch": False},
        {"id": "r2", "player": 0, "pos": 17, "in_home_stretch": False},
    ]
    result = resolve_capture(mover_player_id=0, target_pos=17, tokens=tokens)
    assert result["captured"] == []
    assert result["bonus_roll"] is False
    assert tokens[1]["pos"] == 17
