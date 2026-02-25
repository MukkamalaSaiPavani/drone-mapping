# src/utils.py

import json


def save_tiles_to_json(tiles, output_path):
    """
    Saves tile metadata to JSON.
    """

    serializable_tiles = {}

    for k, v in tiles.items():
        serializable_tiles[k] = {
            "row": v["row"],
            "col": v["col"],
            "bounds": list(v["bounds"])
        }

    with open(output_path, "w") as f:
        json.dump(serializable_tiles, f, indent=4)

    print(f"Saved tile metadata to {output_path}")