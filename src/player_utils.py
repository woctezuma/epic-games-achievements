from typing import Union


def estimate_num_players(
    num_completionists: int, platinum_rarity: float
) -> Union[int, str]:
    num_players: Union[int, str]
    if platinum_rarity == 0:
        num_players = "N/A"
    else:
        platinum_completion_percentage = platinum_rarity / 100
        num_players = int(num_completionists / platinum_completion_percentage)
    return num_players
