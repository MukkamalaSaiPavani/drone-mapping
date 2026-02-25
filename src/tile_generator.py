# src/tile_generator.py

import rasterio
from rasterio.windows import Window


def generate_tile_window(row, col, tile_size, transform):
    """
    Returns tile bounds for a given pixel window.
    """
    window = Window(col, row, tile_size, tile_size)
    bounds = rasterio.windows.bounds(window, transform)
    return bounds