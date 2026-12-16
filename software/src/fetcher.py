import requests

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

DEBUG = False

GTFS_END = f"https://realtime.sdmts.com/api/api/gtfs_realtime/"
ONEBUS_END = f"https://realtime.sdmts.com/api/api/where/"

def fetch_realtime_feed(key: str) -> bytes:
    pb_url = f"{GTFS_END}vehicle-positions-for-agency/MTS.pb?key={key}"

    retry_strategy = Retry(
        total=3,
        status_forcelist=[429, 500, 502, 503],
    )

    if (DEBUG): print("Fetching...")

    adapter = HTTPAdapter(max_retries=retry_strategy)
    http = requests.Session()
    http.mount("https://", adapter)
    http.mount("http://", adapter)

    response = http.get(pb_url)

    if (DEBUG): print("Fetching complete.")
    
    return response.content
