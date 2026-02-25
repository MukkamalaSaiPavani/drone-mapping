# src/path_loader.py

import xml.etree.ElementTree as ET
from shapely.geometry import LineString


def load_path_from_xml(xml_path):
    """
    Loads LineString coordinates from KML file
    and returns a Shapely LineString.
    """

    tree = ET.parse(xml_path)
    root = tree.getroot()

    # KML uses namespace — we must define it
    namespace = {"kml": "http://www.opengis.net/kml/2.2"}

    # Find coordinates inside LineString
    coordinates_element = root.find(
        ".//kml:LineString/kml:coordinates",
        namespace
    )

    if coordinates_element is None:
        raise ValueError("No LineString coordinates found in KML.")

    coordinates_text = coordinates_element.text.strip()

    points = []

    # Coordinates are space separated
    coordinate_pairs = coordinates_text.split()

    for coord in coordinate_pairs:
        lon, lat, _ = coord.split(",")
        points.append((float(lon), float(lat)))

    if len(points) < 2:
        raise ValueError("LineString must contain at least two points.")

    return LineString(points)