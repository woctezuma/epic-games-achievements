from src import query_achievement


def test_get_params_to_query_achievement():
    params = query_achievement.get_params_to_query_achievement("some-id")
    assert params["operationName"] == "Achievement"
    assert params["variables"] == {"sandboxId": "some-id", "locale": "en"}
    assert (
        params["extensions"]["persistedQuery"]["sha256Hash"]
        == query_achievement.PERSISTED_QUERY_SHA256
    )


def test_to_achievement_success(monkeypatch):
    payload = {
        "data": {
            "Achievement": {
                "productAchievementsRecordBySandbox": {"achievementSets": []}
            }
        }
    }
    monkeypatch.setattr(
        query_achievement,
        "send_post_request_to_api",
        lambda params, verbose=True: payload,
    )
    assert query_achievement.to_achievement("some-id", verbose=False) == {
        "achievementSets": []
    }


def test_to_achievement_unexpected_shape(monkeypatch, capsys):
    monkeypatch.setattr(
        query_achievement,
        "send_post_request_to_api",
        lambda params, verbose=True: {
            "errors": [{"message": "PersistedQueryNotFound"}]
        },
    )
    assert query_achievement.to_achievement("some-id", verbose=True) is None
    assert "Unexpected GraphQL response" in capsys.readouterr().out


def test_to_achievement_none_response(monkeypatch):
    monkeypatch.setattr(
        query_achievement, "send_post_request_to_api", lambda params, verbose=True: None
    )
    assert query_achievement.to_achievement("some-id", verbose=False) is None
