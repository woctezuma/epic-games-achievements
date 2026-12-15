from src.trim_utils import trim_achievements, trim_sandbox_ids_dict


def test_trim_achievements_filters_invalid():
    achievements = {
        "id-a": {"achievementSets": [{"isBase": True}]},
        "id-b": None,
        "id-c": {"achievementSets": []},
    }
    trimmed = trim_achievements(achievements, export_to_json=False)
    assert list(trimmed.keys()) == ["id-a"]


def test_trim_sandbox_ids_dict_removes_duplicates():
    sandbox_ids_dict = {"aa": "id-1", "b": "id-1", "c": "id-2"}
    trimmed = trim_sandbox_ids_dict(sandbox_ids_dict)
    assert trimmed == {"b": "id-1", "c": "id-2"}


def test_trim_sandbox_ids_dict_strips_slugs():
    sandbox_ids_dict = {"a ": "id-9", "b": "id-1"}
    trimmed = trim_sandbox_ids_dict(sandbox_ids_dict)
    assert trimmed == {"b": "id-1", "a": "id-9"}
