from ..src import mapper
import sys

sys.path.append("..")

thick_bar = "=================================================="
thin_bar = "--------------------------------------------------"

def main():
    print(f"Test starting...\n{thick_bar}")

    # Test case 1: Vehicle within stop location (arrived)
    # Test case 2: Vehicle outside of stop location (departed)
    
def test_inside_boundary(debug: bool ) -> bool:
    vehicle = {
        "id": 2,
        "route_id": 510, 
        "trip_id": 77781,
        "lat": 32.87829122,
        "lon": -117.23184702
    }

    info = mapper.closest_station(vehicle['trip_id'], vehicle['lat'], vehicle['lon'], vehicle['route_id'])
    print(info)



if __name__=="__main__":
    main()