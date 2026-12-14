from geopy.distance import geodesic

def calculate_distance_meters(coord1: tuple[float,float], coord2: tuple[float,float]):
    return geodesic(coord1, coord2).m


