import fetcher
import parser
import mapper


import os
import time
from dotenv import load_dotenv

# Load .env API_KEY
load_dotenv()
API_KEY = os.getenv("API_KEY")

while(True):
    response = fetcher.fetch_realtime_feed(API_KEY)

    feed = parser.create_feed(response)

    entities = parser.get_entities(feed)

    mapper.map_all_trolleys(entities)    

    print("-----------------------------------------")
    time.sleep(15)