from typing import Any, Dict, List, Optional


def get_all_achievement_sets(achievement_data: Dict[str, Any]) -> List[Dict[str, Any]]:
    return achievement_data["achievementSets"]


def get_base_achievement_sets(achievement_data: Dict[str, Any]) -> List[Dict[str, Any]]:
    all_achievement_sets = get_all_achievement_sets(achievement_data)
    return [e for e in all_achievement_sets if e["isBase"]]


def list_all_unlock_percentages(achievement_data: Dict[str, Any]) -> List[float]:
    return [
        e["achievement"]["rarity"]["percent"] for e in achievement_data["achievements"]
    ]


def compute_max_unlock_percentage(achievement_data: Dict[str, Any]) -> Optional[float]:
    rarity_list = list_all_unlock_percentages(achievement_data)

    if len(rarity_list) > 0:
        rarity = max(rarity_list)
    else:
        rarity = None

    return rarity


def get_platinum_rarity(achievement_data: Dict[str, Any]) -> float:
    return achievement_data["platinumRarity"]["percent"]


def extract_stats_about_achievements(
    achievement_data: Dict[str, Any], verbose: bool = True
) -> Optional[Dict[str, Any]]:
    base_achievement_sets = get_base_achievement_sets(achievement_data)
    if verbose and len(base_achievement_sets) > 1:
        print(f"Several BASE achievement sets are detected: {base_achievement_sets}")

    if len(base_achievement_sets) == 0:
        if verbose:
            print("No BASE achievement set found.")
        return None

    achievement = base_achievement_sets[0]
    achievement["rarity"] = compute_max_unlock_percentage(achievement_data)
    achievement["platinumRarity"] = get_platinum_rarity(achievement_data)

    return achievement
