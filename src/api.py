import time

import requests

DEFAULT_SUBDOMAIN: str = "graphql"
DEFAULT_TIMEOUT: tuple = (5, 30)
MAX_RETRIES: int = 3
RETRY_BACKOFF_SECONDS: int = 5
RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}


def get_graphql_api_url(subdomain: str = DEFAULT_SUBDOMAIN) -> str:
    return f"https://{subdomain}.epicgames.com/ue/graphql"


def send_post_request_to_api(
    json_data, subdomain: str = DEFAULT_SUBDOMAIN, verbose: bool = True
):
    session = requests.Session()

    for attempt in range(1, MAX_RETRIES + 1):
        response = None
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
            time.sleep(RETRY_BACKOFF_SECONDS * attempt)

    return None


def to_data(response, verbose: bool = True):
    if response.ok:
        data = response.json()
    else:
        data = None
        if verbose:
            print(f"Status code = {response.status_code}")
    return data
