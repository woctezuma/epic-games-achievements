import argparse

from src.achievements import load_achievements
from src.rankings import aggregate_ranking, export_ranking_to_csv
from src.sandboxes import load_sandbox_ids_dict
from src.tracker_utils import export_sandbox_ids_for_tracker
from src.trim_utils import trim_achievements, trim_sandbox_ids_dict


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Export trimmed achievements and the game ranking to CSV/JSON."
    )
    parser.add_argument(
        "--export-json",
        action="store_true",
        help="Also export trimmed achievements to JSON.",
    )
    args = parser.parse_args()

    sandbox_ids_dict = load_sandbox_ids_dict()
    sandbox_ids_dict = trim_sandbox_ids_dict(sandbox_ids_dict)

    achievements = load_achievements()
    achievements = trim_achievements(achievements, export_to_json=args.export_json)

    ranking = aggregate_ranking(sandbox_ids_dict, achievements)
    export_ranking_to_csv(ranking)

    export_sandbox_ids_for_tracker(sandbox_ids_dict, achievements)

    return


if __name__ == "__main__":
    main()
