import geo_math
import pandas as pd

def map_all_trolleys(entities: list[dict]):
    for vehicle in entities:
        trip_id = vehicle['trip_id']
        lat = vehicle['lat']
        lon = vehicle['lon']

        closest_station(trip_id, lat, lon)

def closest_station(trip_id: int, lat: float, lon: float):
    df = pd.read_csv(r'software\reference\mts_processed\all_routes.csv', index_col=False)
    temp_df = df[df['trip_id']==trip_id]

    train_coord = [lat, lon]

    for row in temp_df.itertuples():
        stop_id = row.stop_id
        stop_coord = [row.stop_lat, row.stop_lon]
        d = geo_math.calculate_distance_meters(train_coord, stop_coord)

        if (d < 50):
            print(f"Arrived at station: {stop_id} ({row.stop_name})")
        