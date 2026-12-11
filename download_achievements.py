import argparse

from src.achievements import download_achievements
from src.sandboxes import load_sandbox_ids_dict


def main():
    parser = argparse.ArgumentParser(
        description="Download the achievements associated with every sandbox ID."
    )
    parser.add_argument(
        "--save-every",
        type=int,
        default=60,
        help="Save progress to disk every N sandbox IDs (default: 60).",
    )
    parser.add_argument(
        "--quiet", action="store_true", help="Disable verbose output."
    )
    args = parser.parse_args()

    sandbox_ids_dict = load_sandbox_ids_dict()
    sandbox_ids = set(sandbox_ids_dict.values())

    download_achievements(
        sandbox_ids, save_every=args.save_every, verbose=not args.quiet
    )

    return


if __name__ == "__main__":
    main()
