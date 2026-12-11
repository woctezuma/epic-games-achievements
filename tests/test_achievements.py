from src.achievements import has_a_valid_field_value, is_a_valid_achievement


def test_has_a_valid_field_value():
    assert has_a_valid_field_value({"a": 1}, "a")
    assert not has_a_valid_field_value({"a": None}, "a")
    assert not has_a_valid_field_value({}, "a")


def test_is_a_valid_achievement():
    assert is_a_valid_achievement({"achievementSets": [{"isBase": True}]})
    assert not is_a_valid_achievement(None)
    assert not is_a_valid_achievement({"achievementSets": None})
    assert not is_a_valid_achievement({"achievementSets": []})
    assert not is_a_valid_achievement({})
