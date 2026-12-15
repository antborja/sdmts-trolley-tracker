import requests

GTFS_END = f"https://realtime.sdmts.com/api/api/gtfs_realtime/"
ONEBUS_END = f"https://realtime.sdmts.com/api/api/where/"

def fetch_realtime_feed(key: str) -> bytes:
    pb_url = f"{GTFS_END}vehicle-positions-for-agency/MTS.pb?key={key}"
    response = requests.get(pb_url)
    response.raise_for_status()
    
    return response.content
