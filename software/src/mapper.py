import geo_math
import pandas as pd
from datetime import datetime
from zoneinfo import ZoneInfo

DEBUG = True

def map_all_trolleys(entities: list[dict]):
    #log = pd.DataFrame(columns=['route', 'stop_id', 'stop_name', 'expected_arrival', 'actual_arrival'])
    log = pd.read_csv('software/src/arrival_log.csv')

    if(DEBUG): print(log)
    if(DEBUG): print(log.shape)
    if (DEBUG): print("Mapping all trolleys...")

    for vehicle in entities:
        trip_id = vehicle['trip_id']
        lat = vehicle['lat']
        lon = vehicle['lon']
        route_id = vehicle['route_id']

        info = closest_station(trip_id, lat, lon, route_id)

        la_time = datetime.now(ZoneInfo("America/Los_Angeles")).strftime("%H:%M:%S")
        if (info): log.loc[len(log)] = [info['stop_route'], info['trip_id'], info['station_id'], info['stop_name'], info['exp_arr'], la_time]
        
    log.to_csv(r'.\software\src\arrival_log.csv', index=False)

def closest_station(trip_id: int, lat: float, lon: float, route_id: int) -> dict:
    routes_df = pd.read_csv(r'software\reference\mts_processed\all_routes.csv', index_col=False)
    trips_df = routes_df[routes_df['trip_id']==trip_id]
    trolley_coord = [lat, lon]
    closest_stop_name = ""
    closest_stop_distance = 1000000
    closest_stop_id = 0

    # Each stop_id has a unique linear journey, thus the closest station will always be on that route
    for row in trips_df.itertuples():
        stop_coord = [row.stop_lat, row.stop_lon]
        d = geo_math.calculate_distance_meters(trolley_coord, stop_coord)     # calculation function returns d >= 0 always
        
        if (d < closest_stop_distance):
            closest_stop_distance = d
            closest_stop_name = row.stop_name
            closest_stop_id = row.stop_id

        if (d < 200):
            print(f"ROUTE {route_id} - Arrived at station: {row.stop_name} ({row.stop_id}), Expected {row.arrival_time}")
            info = {
                "trip_id": trip_id,
                "stop_route": route_id,
                "station_id": row.stop_id,
                "stop_name": row.stop_name,
                "exp_arr": row.arrival_time
            }

            return info

    print(f"ROUTE {route_id} - None found. Closest stop: {closest_stop_name} ({closest_stop_id}), {closest_stop_distance}m")
    return {}

        

