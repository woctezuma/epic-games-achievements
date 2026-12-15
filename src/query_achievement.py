from src.api import send_post_request_to_api

PERSISTED_QUERY_SHA256: str = (
    "7d54399ad8b8b5538bc2d93ee66b07014432b5488945cda35fe0b1fc70eea83a"
)


def get_params_to_query_achievement(sandbox_id: str) -> dict:
    params = {
        "operationName": "Achievement",
        "variables": {"sandboxId": sandbox_id, "locale": "en"},
        "extensions": {
            "persistedQuery": {
                "version": 1,
                "sha256Hash": PERSISTED_QUERY_SHA256,
            }
        },
    }

    return params


def to_achievement(sandbox_id: str, verbose: bool = True):
    params = get_params_to_query_achievement(sandbox_id)
    data = send_post_request_to_api(params, verbose=verbose)
    try:
        achievement = data["data"]["Achievement"]["productAchievementsRecordBySandbox"]
    except (TypeError, KeyError):
        achievement = None
        if verbose and data is not None:
            print(
                f"Unexpected GraphQL response for sandboxId={sandbox_id} "
                f"(the persisted query hash may be outdated): {str(data)[:500]}"
            )
    return achievement
