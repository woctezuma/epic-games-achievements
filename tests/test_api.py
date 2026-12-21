import requests

from src import api


class FakeResponse:
    def __init__(self, status_code, payload=None, headers=None):
        self.status_code = status_code
        self.ok = 200 <= status_code < 400
        self._payload = payload
        self.headers = headers or {}

    def json(self):
        return self._payload


class FakeSession:
    def __init__(self, outcomes):
        self.outcomes = list(outcomes)
        self.calls = 0

    def post(self, *args, **kwargs):
        self.calls += 1
        outcome = self.outcomes.pop(0)
        if isinstance(outcome, Exception):
            raise outcome
        return outcome


def patch_session(monkeypatch, outcomes):
    session = FakeSession(outcomes)
    monkeypatch.setattr(api, "_SESSION", session)
    monkeypatch.setattr(api.time, "sleep", lambda seconds: None)
    return session


def test_get_graphql_api_url_default():
    assert api.get_graphql_api_url() == "https://graphql.epicgames.com/ue/graphql"


def test_get_graphql_api_url_custom_subdomain():
    assert (
        api.get_graphql_api_url(subdomain="foo")
        == "https://foo.epicgames.com/ue/graphql"
    )


def test_get_session_reuses_connection(monkeypatch):
    created = []

    def fake_session_factory():
        session = FakeSession([])
        created.append(session)
        return session

    monkeypatch.setattr(api, "_SESSION", None)
    monkeypatch.setattr(api.requests, "Session", fake_session_factory)

    first = api.get_session()
    second = api.get_session()

    assert first is second
    assert len(created) == 1


def test_to_data_ok():
    response = FakeResponse(200, {"data": 1})
    assert api.to_data(response, verbose=False) == {"data": 1}


def test_to_data_error():
    response = FakeResponse(500)
    assert api.to_data(response, verbose=False) is None


def test_send_post_request_success_first_try(monkeypatch):
    session = patch_session(monkeypatch, [FakeResponse(200, {"data": "ok"})])
    assert api.send_post_request_to_api({}, verbose=False) == {"data": "ok"}
    assert session.calls == 1


def test_send_post_request_retries_on_retryable_status(monkeypatch):
    session = patch_session(
        monkeypatch, [FakeResponse(503), FakeResponse(200, {"data": "ok"})]
    )
    assert api.send_post_request_to_api({}, verbose=False) == {"data": "ok"}
    assert session.calls == 2


def test_send_post_request_gives_up_after_max_retries(monkeypatch):
    monkeypatch.setattr(api, "MAX_RETRIES", 2)
    session = patch_session(monkeypatch, [FakeResponse(429), FakeResponse(500)])
    assert api.send_post_request_to_api({}, verbose=False) is None
    assert session.calls == 2


def test_send_post_request_retries_on_connection_error(monkeypatch):
    session = patch_session(
        monkeypatch,
        [requests.ConnectionError("boom"), FakeResponse(200, {"data": "ok"})],
    )
    assert api.send_post_request_to_api({}, verbose=False) == {"data": "ok"}
    assert session.calls == 2


def test_send_post_request_does_not_retry_on_client_error(monkeypatch):
    session = patch_session(monkeypatch, [FakeResponse(404)])
    assert api.send_post_request_to_api({}, verbose=False) is None
    assert session.calls == 1


def test_send_post_request_honors_retry_after(monkeypatch):
    delays = []
    session = FakeSession(
        [
            FakeResponse(429, headers={"Retry-After": "7"}),
            FakeResponse(200, {"data": "ok"}),
        ]
    )
    monkeypatch.setattr(api, "_SESSION", session)
    monkeypatch.setattr(api.time, "sleep", lambda seconds: delays.append(seconds))

    assert api.send_post_request_to_api({}, verbose=False) == {"data": "ok"}
    assert session.calls == 2
    assert delays == [7.0]


def test_send_post_request_ignores_invalid_retry_after(monkeypatch):
    delays = []
    session = FakeSession(
        [
            FakeResponse(429, headers={"Retry-After": "not-a-number"}),
            FakeResponse(200, {"data": "ok"}),
        ]
    )
    monkeypatch.setattr(api, "_SESSION", session)
    monkeypatch.setattr(api.time, "sleep", lambda seconds: delays.append(seconds))

    assert api.send_post_request_to_api({}, verbose=False) == {"data": "ok"}
    assert delays == [api.RETRY_BACKOFF_SECONDS * 1]


def test_get_retry_delay_without_response():
    assert api.get_retry_delay(None, 2) == api.RETRY_BACKOFF_SECONDS * 2
