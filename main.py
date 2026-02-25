# main.py

from src.config import (
    GEOTIFF_PATH,
    XML_PATH,
    TILE_SIZE,
    BUFFER_DISTANCE
)
from src.corridor_extractor import (
    extract_corridor_tiles,
    get_tile_coordinates
)
from src.utils import save_tiles_to_json


def main():

    print("Extracting corridor tiles...")

    tiles = extract_corridor_tiles(
        GEOTIFF_PATH,
        XML_PATH,
        TILE_SIZE,
        BUFFER_DISTANCE
    )

    print(f"Total corridor tiles found: {len(tiles)}")

    for tile_id, data in tiles.items():
        print(f"Tile {tile_id} → {data['bounds']}")

    # Example: Get coordinates of tile number 0
    tile_number = 5
    coords = get_tile_coordinates(tiles, tile_number)

    if coords:
        print(f"\nCoordinates of tile {tile_number}: {coords}")
    else:
        print("Invalid tile number")

    # Save metadata
    save_tiles_to_json(
        tiles,
        "data/output/selected_tiles.json"
    )


if __name__ == "__main__":
    main()