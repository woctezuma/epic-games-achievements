from src.achievement_utils import (
    compute_max_unlock_percentage,
    extract_stats_about_achievements,
    get_base_achievement_sets,
    list_all_unlock_percentages,
)


def make_achievement_data(sets, achievements, platinum_percent=10):
    return {
        "achievementSets": sets,
        "achievements": achievements,
        "platinumRarity": {"percent": platinum_percent},
    }


def test_get_base_achievement_sets():
    data = make_achievement_data(
        [{"isBase": True}, {"isBase": False}], [], platinum_percent=0
    )
    assert get_base_achievement_sets(data) == [{"isBase": True}]


def test_list_all_unlock_percentages():
    data = make_achievement_data(
        [],
        [
            {"achievement": {"rarity": {"percent": 30}}},
            {"achievement": {"rarity": {"percent": 70}}},
        ],
    )
    assert list_all_unlock_percentages(data) == [30, 70]


def test_compute_max_unlock_percentage():
    data = make_achievement_data(
        [],
        [
            {"achievement": {"rarity": {"percent": 30}}},
            {"achievement": {"rarity": {"percent": 70}}},
        ],
    )
    assert compute_max_unlock_percentage(data) == 70


def test_compute_max_unlock_percentage_empty():
    data = make_achievement_data([], [], platinum_percent=0)
    assert compute_max_unlock_percentage(data) is None


def test_extract_stats_about_achievements():
    base_set = {
        "isBase": True,
        "numProgressed": 100,
        "numCompleted": 10,
        "totalAchievements": 5,
        "totalXP": 1000,
    }
    data = make_achievement_data(
        [base_set, {"isBase": False}],
        [{"achievement": {"rarity": {"percent": 55}}}],
        platinum_percent=10,
    )
    result = extract_stats_about_achievements(data, verbose=False)
    assert result["numProgressed"] == 100
    assert result["rarity"] == 55
    assert result["platinumRarity"] == 10


def test_extract_stats_about_achievements_without_base_set(capsys):
    data = make_achievement_data([{"isBase": False}], [], platinum_percent=0)
    assert extract_stats_about_achievements(data, verbose=True) is None
    assert "No BASE achievement set" in capsys.readouterr().out
