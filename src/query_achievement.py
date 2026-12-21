from typing import Any, Dict, Optional

from src.api import send_post_request_to_api

PERSISTED_QUERY_SHA256: str = (
    "7d54399ad8b8b5538bc2d93ee66b07014432b5488945cda35fe0b1fc70eea83a"
)


def get_params_to_query_achievement(sandbox_id: str) -> Dict[str, Any]:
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


def to_achievement(sandbox_id: str, verbose: bool = True) -> Optional[Dict[str, Any]]:
    params = get_params_to_query_achievement(sandbox_id)
    data = send_post_request_to_api(params, verbose=verbose)
    achievement: Optional[Dict[str, Any]] = None
    try:
        if data is not None:
            achievement = data["data"]["Achievement"][
                "productAchievementsRecordBySandbox"
            ]
    except (TypeError, KeyError):
        if verbose:
            print(
                f"Unexpected GraphQL response for sandboxId={sandbox_id} "
                f"(the persisted query hash may be outdated): {str(data)[:500]}"
            )
    return achievement
