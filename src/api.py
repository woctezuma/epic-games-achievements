import time
from typing import Any, Dict, Optional, Tuple

import requests

DEFAULT_SUBDOMAIN: str = "graphql"
DEFAULT_TIMEOUT: Tuple[int, int] = (5, 30)
MAX_RETRIES: int = 3
RETRY_BACKOFF_SECONDS: int = 5
RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}

_SESSION: Optional[requests.Session] = None


def get_session() -> requests.Session:
    global _SESSION
    if _SESSION is None:
        _SESSION = requests.Session()
    return _SESSION


def get_graphql_api_url(subdomain: str = DEFAULT_SUBDOMAIN) -> str:
    return f"https://{subdomain}.epicgames.com/ue/graphql"


def get_retry_delay(response: Optional[requests.Response], attempt: int) -> float:
    if response is not None:
        retry_after = response.headers.get("Retry-After")
        if retry_after is not None:
            try:
                return max(0.0, float(retry_after))
            except ValueError:
                pass
    return RETRY_BACKOFF_SECONDS * attempt


def send_post_request_to_api(
    json_data: Dict[str, Any],
    subdomain: str = DEFAULT_SUBDOMAIN,
    verbose: bool = True,
) -> Optional[Dict[str, Any]]:
    session = get_session()

    for attempt in range(1, MAX_RETRIES + 1):
        response: Optional[requests.Response] = None
        try:
            response = session.post(
                get_graphql_api_url(subdomain=subdomain),
                json=json_data,
                timeout=DEFAULT_TIMEOUT,
            )
        except requests.RequestException as e:
            if verbose:
                print(f"Request error on attempt {attempt}/{MAX_RETRIES}: {e}")

        if response is not None:
            is_retryable = response.status_code in RETRYABLE_STATUS_CODES
            if not is_retryable or attempt == MAX_RETRIES:
                return to_data(response, verbose=verbose)
            if verbose:
                print(
                    f"Status code = {response.status_code} on attempt {attempt}/{MAX_RETRIES}, retrying..."
                )

        if attempt < MAX_RETRIES:
            time.sleep(get_retry_delay(response, attempt))

    return None


def to_data(
    response: requests.Response, verbose: bool = True
) -> Optional[Dict[str, Any]]:
    data: Optional[Dict[str, Any]]
    if response.ok:
        data = response.json()
    else:
        data = None
        if verbose:
            print(f"Status code = {response.status_code}")
    return data
