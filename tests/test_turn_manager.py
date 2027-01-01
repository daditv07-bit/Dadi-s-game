from core.turn_manager import next_turn_state


def test_three_sixes_forfeits_and_passes_turn():
    res = next_turn_state(
        current_player=0,
        num_players=4,
        rolled_value=6,
        consecutive_sixes=2,
        captured_opponent=False,
    )
    assert res["forfeit_move"] is True
    assert res["next_player"] == 1
    assert res["consecutive_sixes"] == 0


def test_capture_grants_extra_roll():
    res = next_turn_state(
        current_player=1,
        num_players=4,
        rolled_value=3,
        consecutive_sixes=0,
        captured_opponent=True,
    )
    assert res["extra_roll"] is True
    assert res["next_player"] == 1
