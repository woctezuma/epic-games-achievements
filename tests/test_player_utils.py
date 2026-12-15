from src.player_utils import estimate_num_players


def test_estimate_num_players():
    assert estimate_num_players(20, 10) == 200
    assert estimate_num_players(831, 0.1) == 831000


def test_estimate_num_players_zero_rarity():
    assert estimate_num_players(10, 0) == "N/A"
