import geo_math
import pandas as pd

DEBUG = True

def map_all_trolleys(entities: list[dict]):
    for vehicle in entities:
        trip_id = vehicle['trip_id']
        lat = vehicle['lat']
        lon = vehicle['lon']
        route_id = vehicle['route_id']

        closest_station(trip_id, lat, lon, route_id)

def closest_station(trip_id: int, lat: float, lon: float, route_id: int):
    routes_df = pd.read_csv(r'software\reference\mts_processed\all_routes.csv', index_col=False)
    trips_df = routes_df[routes_df['trip_id']==trip_id]
    trolley_coord = [lat, lon]

    # Each stop_id has a unique linear journey, thus the closest station will always be on that route
    for row in trips_df.itertuples():
        stop_id = row.stop_id
        stop_coord = [row.stop_lat, row.stop_lon]
        d = geo_math.calculate_distance_meters(trolley_coord, stop_coord)     # calculation function returns d >= 0 always

        if (d < 75):
            print(f"ROUTE {route_id} - Arrived at station: {stop_id} ({row.stop_name}), Expected {row.arrival_time}")

