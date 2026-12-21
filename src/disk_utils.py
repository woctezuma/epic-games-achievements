import json
import pathlib
from typing import Any, Union


def save_json(data: Any, filename: str, prettify: bool = False) -> None:
    with open(filename, "w", encoding="utf8") as f:
        if prettify:
            json.dump(data, f, indent=4, sort_keys=True)
        else:
            json.dump(data, f)


def load_json(filename: str) -> Any:
    with open(filename, "r", encoding="utf8") as f:
        data = json.load(f)
    return data


def get_data_folder() -> str:
    folder_name = "data"
    pathlib.Path(folder_name).mkdir(exist_ok=True)
    return folder_name


def get_store_data_fname(iter_no: Union[int, str]) -> str:
    folder_name = get_data_folder()
    return f"{folder_name}/store_data_{iter_no}.json"


def get_sandbox_ids_fname() -> str:
    folder_name = get_data_folder()
    return f"{folder_name}/sandbox_ids.json"


def get_achievements_fname() -> str:
    folder_name = get_data_folder()
    return f"{folder_name}/achievements.json"


def get_trimmed_achievements_fname() -> str:
    folder_name = get_data_folder()
    return f"{folder_name}/trimmed_achievements.json"


def get_ranking_fname() -> str:
    folder_name = get_data_folder()
    return f"{folder_name}/egs_achievements.csv"


def get_tracker_export_fname() -> str:
    folder_name = get_data_folder()
    return f"{folder_name}/sandbox_ids_for_tracker.json"
