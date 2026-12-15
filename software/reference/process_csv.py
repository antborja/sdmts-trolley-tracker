import pandas as pd

DEBUG = True

# All dtypes will temporarily be strings until logic is finalized - AB
trips = pd.read_csv(r"software\reference\mts_raw\trips.txt", index_col=False)
stops = pd.read_csv(r"software\reference\mts_raw\stops.txt", index_col=False)
stop_times = pd.read_csv(r"software\reference\mts_raw\stop_times.txt", index_col=False, low_memory=False)
routes = pd.read_csv(r"software\reference\mts_raw\routes.txt", index_col=False)
combined_df =pd.DataFrame()

# All routes, in the order of Blue, Copper, Green, Orange
lines = ['510', '535', '530', '520']
names = ["blue", "copper", "green", "orange"]

for i in range(0,4):
    temp_trips = trips[trips['route_id']==lines[i]]

    if (DEBUG): print(f"{names[i]} raw trips.txt shape: {temp_trips.shape}")

    temp_trips = temp_trips[['route_id', 'trip_id']]

    result1 = pd.merge(stop_times, temp_trips, on='trip_id', how='inner')
    result1 = result1[['route_id', 'trip_id', 'stop_sequence', 'stop_id', 'arrival_time']] # Remove arrival_time after testing - AB

    stops['stop_id']=stops['stop_id'].astype(str)       # Temporary fix to dtype comparison issue during 
    result1['stop_id']=result1['stop_id'].astype(str)   # merge operation between result1 and stops

    result2 = pd.merge(result1, stops, on='stop_id', how='inner')
    result2 = result2[['route_id', 'trip_id', 'stop_sequence', 'stop_id', 'stop_lat', 'stop_lon', 'stop_name', 'arrival_time']]     # Remove 'stop_name'
                                                                                                                    # eventually - AB 
    result2.to_csv(rf'software\reference\mts_processed\{names[i]}.csv', index=False)

    if (DEBUG): print(f"{names[i]} df shape: {result2.shape}")

    combined_df = pd.concat([combined_df, result2], ignore_index=True)

combined_df.to_csv(rf'software\reference\mts_processed\all_routes.csv', index=False)