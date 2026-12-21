from typing import Any, Dict, List

from src.achievement_utils import extract_stats_about_achievements
from src.disk_utils import get_ranking_fname
from src.player_utils import estimate_num_players


def aggregate_ranking(
    sandbox_ids_dict: Dict[str, str], achievements: Dict[str, Any]
) -> List[Dict[str, Any]]:
    ranking = list()

    for slug, sandbox_id in sandbox_ids_dict.items():
        try:
            achievement_data = achievements[sandbox_id]
        except KeyError:
            continue

        achievement = extract_stats_about_achievements(achievement_data)
        if achievement is None:
            continue

        ranking.append(
            {
                "slug": slug,
                "id": sandbox_id,
                "num_progressed": achievement["numProgressed"],
                "num_completed": achievement["numCompleted"],
                "num_achievements": achievement["totalAchievements"],
                "total_xp": achievement["totalXP"],
                "rarity": achievement["rarity"],
                "platinum_rarity": achievement["platinumRarity"],
                "estimated_num_players": estimate_num_players(
                    achievement["numCompleted"], achievement["platinumRarity"]
                ),
            }
        )

    return ranking


def sort_ranking(ranking: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return sorted(ranking, key=lambda x: x["num_progressed"], reverse=True)


def export_ranking_to_csv(ranking: List[Dict[str, Any]]) -> None:
    with open(get_ranking_fname(), "w", encoding="utf8") as f:
        f.write(
            "Game slug, #players (via EOS overlay), #completionists, % of completionists, #players (estimate), #achievements, Max % for an achievement, Total XP\n"
        )
        for entry in sort_ranking(ranking):
            f.write(
                f"{entry['slug']},{entry['num_progressed']},{entry['num_completed']},{entry['platinum_rarity']},{entry['estimated_num_players']},{entry['num_achievements']},{entry['rarity']},{entry['total_xp']}\n"
            )

    return
