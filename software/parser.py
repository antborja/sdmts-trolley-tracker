from google.transit import gtfs_realtime_pb2
import api_client as api

def create_feed(raw_data: bytes) -> gtfs_realtime_pb2.FeedMessage:
    feed = gtfs_realtime_pb2.FeedMessage()
    feed.ParseFromString(raw_data)

    return feed