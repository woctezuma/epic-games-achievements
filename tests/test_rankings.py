from src import rankings
from src.rankings import aggregate_ranking, export_ranking_to_csv, sort_ranking


def make_achievement_data(num_progressed, platinum_percent):
    return {
        "achievementSets": [
            {
                "isBase": True,
                "numProgressed": num_progressed,
                "numCompleted": 20,
                "totalAchievements": 10,
                "totalXP": 1000,
            }
        ],
        "achievements": [
            {"achievement": {"rarity": {"percent": 80}}},
            {"achievement": {"rarity": {"percent": 40}}},
        ],
        "platinumRarity": {"percent": platinum_percent},
    }


def test_sort_ranking():
    ranking = [{"num_progressed": 1}, {"num_progressed": 300}, {"num_progressed": 20}]
    assert [e["num_progressed"] for e in sort_ranking(ranking)] == [300, 20, 1]


def test_aggregate_ranking_skips_missing_and_baseless():
    sandbox_ids_dict = {"game-a": "id-a", "game-b": "id-b", "game-c": "id-c"}
    achievements = {
        "id-a": make_achievement_data(200, 10),
        "id-b": {
            "achievementSets": [{"isBase": False}],
            "achievements": [],
            "platinumRarity": {"percent": 0},
        },
    }
    ranking = aggregate_ranking(sandbox_ids_dict, achievements)
    assert len(ranking) == 1
    entry = ranking[0]
    assert entry["slug"] == "game-a"
    assert entry["num_progressed"] == 200
    assert entry["num_completed"] == 20
    assert entry["num_achievements"] == 10
    assert entry["total_xp"] == 1000
    assert entry["rarity"] == 80
    assert entry["platinum_rarity"] == 10
    assert entry["estimated_num_players"] == 200


def test_export_ranking_to_csv(tmp_path, monkeypatch):
    monkeypatch.setattr(
        rankings, "get_ranking_fname", lambda: str(tmp_path / "ranking.csv")
    )
    ranking = [
        {
            "slug": "game-b",
            "num_progressed": 5,
            "num_completed": 1,
            "platinum_rarity": 20,
            "estimated_num_players": 5,
            "num_achievements": 2,
            "rarity": 50,
            "total_xp": 200,
        },
        {
            "slug": "game-a",
            "num_progressed": 100,
            "num_completed": 10,
            "platinum_rarity": 10,
            "estimated_num_players": 100,
            "num_achievements": 10,
            "rarity": 80,
            "total_xp": 1000,
        },
    ]
    export_ranking_to_csv(ranking)
    lines = (tmp_path / "ranking.csv").read_text(encoding="utf8").splitlines()
    assert lines[0].startswith("Game slug,")
    assert lines[1].startswith("game-a,")
    assert lines[2].startswith("game-b,")
