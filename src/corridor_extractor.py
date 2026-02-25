# src/corridor_extractor.py

import rasterio
from shapely.geometry import box
from .path_loader import load_path_from_xml
from .tile_generator import generate_tile_window


def extract_corridor_tiles(
    geotiff_path,
    xml_path,
    tile_size,
    buffer_distance
):
    """
    Extracts only tiles intersecting buffered path corridor.
    """

    tiles = {}

    with rasterio.open(geotiff_path) as src:

        # Load mission path
        line = load_path_from_xml(xml_path)

        # Create buffer corridor
        buffer_polygon = line.buffer(buffer_distance)

        # Bounding box of corridor
        minx, miny, maxx, maxy = buffer_polygon.bounds

        # Convert geographic bounds → pixel indices
        row_min, col_min = src.index(minx, maxy)
        row_max, col_max = src.index(maxx, miny)

        # Clamp within image limits
        row_min = max(0, row_min)
        col_min = max(0, col_min)
        row_max = min(src.height, row_max)
        col_max = min(src.width, col_max)

        tile_id = 0

        for row in range(row_min, row_max, tile_size):
            for col in range(col_min, col_max, tile_size):

                bounds = generate_tile_window(
                    row, col, tile_size, src.transform
                )

                tile_polygon = box(*bounds)

                if tile_polygon.intersects(buffer_polygon):
                    tiles[tile_id] = {
                        "row": row,
                        "col": col,
                        "bounds": bounds
                    }

                    tile_id += 1

    return tiles


def get_tile_coordinates(tiles, tile_number):
    """
    Returns geographic bounds of a given tile number.
    """

    if tile_number in tiles:
        return tiles[tile_number]["bounds"]
    else:
        return None