from ..src import mapper
import sys
import pandas as pd

sys.path.append("..")

thick_bar = "=================================================="
thin_bar = "--------------------------------------------------"

def main():
    print(f"Test starting...\n{thick_bar}")

    # Test case 1: Vehicle within stop location (arrived)
    if not test_inside_boundary(True):
        print("test_inside_boundary() failed!")
    # Test case 2: Vehicle outside of stop location (departed or far)
    if not test_outside_boundary(True):
        print("test_outside_boundary() failed!")
    # Test case 3: Mapping all trolleys and writing to a csv
    if not test_mapping_all(True):
        print("test_mapping_all() failed!")

# Tests for when a trolley is at a station
def test_inside_boundary(debug: bool ) -> bool:
    # TEST CASE 1: Vehicle directly on top of station
    vehicle = {
        "id": 1,
        "route_id": 510, 
        "trip_id": 19636122,
        "lat": 32.87829122,     # UCSD Central Campus
        "lon": -117.23184702    # coordinates
    }
    stop_id = 77781
    stop_name = "UCSD Central Campus Station"

    info = mapper.closest_station(vehicle['trip_id'], vehicle['lat'], vehicle['lon'], vehicle['route_id'])

    if (info['stop_route'] != 510):
        print(f"Vehicle {vehicle['id']}: Incorrect stop_route. Expected {vehicle['route_id']}, received {info['stop_route']}")
        return False
    if (info['station_id'] != stop_id):
        print(f"Vehicle {vehicle['id']}: Incorrect station_id. Expected {stop_id}, received {info['station_id']}")
        return False
    if (info['stop_name'] != stop_name):
        print(f"Vehicle {vehicle['id']}: Incorrect stop_name. Expected {stop_name}. Received {info['stop_name']}")
        return False

    # TEST CASE 2: Vehicle directly on a shared station
    vehicle = {
        "id": 2,
        "route_id": 510, 
        "trip_id": 19635533,
        "lat": 32.754697,       # Old Town Station
        "lon": -117.19954799    # coordinates
    }

    stop_id = 75043
    stop_name = "Old Town Station"

    info = mapper.closest_station(vehicle['trip_id'], vehicle['lat'], vehicle['lon'], vehicle['route_id'])

    if (info['stop_route'] != 510):
        print(f"Vehicle {vehicle['id']}: Incorrect stop_route. Expected {vehicle['route_id']}, received {info['stop_route']}")
        return False
    if (info['station_id'] != stop_id):
        print(f"Vehicle {vehicle['id']}: Incorrect station_id. Expected {stop_id}, received {info['station_id']}")
        return False
    if (info['stop_name'] != stop_name):
        print(f"Vehicle {vehicle['id']}: Incorrect stop_name. Expected {stop_name}. Received {info['stop_name']}")
        return False

    # TEST CASE 3: Vehicle somewhere within the station, but not directly on top
    vehicle = {
        "id": 3,
        "route_id": 510, 
        "trip_id": 19635533,
        "lat": 32.755380417600264,      # Somewhere at the edge of the 
        "lon": -117.19980796574792      # physical Old Town Station platform
    }

    stop_id = 75043
    stop_name = "Old Town Station"

    info = mapper.closest_station(vehicle['trip_id'], vehicle['lat'], vehicle['lon'], vehicle['route_id'])

    if (info['stop_route'] != 510):
        print(f"Vehicle {vehicle['id']}: Incorrect stop_route. Expected {vehicle['route_id']}, received {info['stop_route']}")
        return False
    if (info['station_id'] != stop_id):
        print(f"Vehicle {vehicle['id']}: Incorrect station_id. Expected {stop_id}, received {info['station_id']}")
        return False
    if (info['stop_name'] != stop_name):
        print(f"Vehicle {vehicle['id']}: Incorrect stop_name. Expected {stop_name}. Received {info['stop_name']}")
        return False
    

    return True

def test_outside_boundary(debug: bool) -> bool:
    # TEST CASE 1: Vehicle somehow leaves the tracks and goes to LA
    vehicle = {
        "id": 1,
        "route_id": 510, 
        "trip_id": 19636122,
        "lat": 34.16884611328297,      # North Hollywood Station coords
        "lon": -118.37660978061474     # (Potential LA project?? Comment y or n down below)
    }

    info = mapper.closest_station(vehicle['trip_id'], vehicle['lat'], vehicle['lon'], vehicle['route_id'])

    if info:
        print(f"Vehicle {vehicle['id']}: Mapper returned info with data. Expected empty dict, received {info}")
        return False

    # TEST CASE 2: Vehicle in-between two close stations
    vehicle = {
        "id": 2,
        "route_id": 510, 
        "trip_id": 19636122,
        "lat": 32.87631030405925,       # In-between UCSD Central Campus
        "lon": -117.22978491044785      # and VA Medical Center
    }

    info = mapper.closest_station(vehicle['trip_id'], vehicle['lat'], vehicle['lon'], vehicle['route_id'])

    if info:
        print(f"Vehicle {vehicle['id']}: Mapper returned info with data. Expected empty dict, received {info}")
        return False
    return True

def test_mapping_all(debug: bool) -> bool:
    vehicle1 = {
        "id": 1,
        "route_id": 510, 
        "trip_id": 19636122,
        "lat": 32.87829122,     # UCSD Central Campus
        "lon": -117.23184702    # coordinates
    }
    vehicle2 = {
        "id": 2,
        "route_id": 510, 
        "trip_id": 19635533,
        "lat": 32.754697,       # Old Town Station
        "lon": -117.19954799    # coordinates
    }
    vehicle3 = {
        "id": 3,
        "route_id": 510, 
        "trip_id": 19636122,
        "lat": 32.87631030405925,       # In-between UCSD Central Campus
        "lon": -117.22978491044785      # and VA Medical Center
    }

    trolleys = [vehicle1, vehicle2, vehicle3]

    mapper.map_all_trolleys(trolleys)

    return True


if __name__=="__main__":
    main()