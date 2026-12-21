from typing import Any, Collection, Dict, Optional

from src.disk_utils import get_achievements_fname, load_json, save_json
from src.query_achievement import to_achievement


def has_a_valid_field_value(dictionary: Dict[str, Any], keyword: str) -> bool:
    return bool(keyword in dictionary and dictionary[keyword] is not None)


def is_a_valid_achievement(achievement: Optional[Dict[str, Any]]) -> bool:
    if achievement is None:
        return False
    is_valid = (
        has_a_valid_field_value(achievement, "achievementSets")
        and len(achievement["achievementSets"]) > 0
    )

    return is_valid


def download_achievements(
    sandbox_ids: Collection[str], save_every: int = 60, verbose: bool = True
) -> Dict[str, Any]:
    achievements = load_achievements()

    iter = 0
    for iter, id in enumerate(sandbox_ids, start=1):
        if id in achievements and is_a_valid_achievement(achievements[id]):
            continue

        achievement = to_achievement(id, verbose=verbose)

        if verbose and achievement is not None:
            print(f"{id} -> {achievement}")

        achievements[id] = achievement

        if iter % save_every == 0:
            save_json(achievements, get_achievements_fname())
            if verbose:
                print(f"Saving {iter}/{len(sandbox_ids)}")

    save_json(achievements, get_achievements_fname())
    if verbose:
        print(f"Finally saving {iter}/{len(sandbox_ids)}")

    return achievements


def load_achievements() -> Dict[str, Any]:
    try:
        achievements = load_json(get_achievements_fname())
    except FileNotFoundError:
        achievements = dict()
    return achievements
