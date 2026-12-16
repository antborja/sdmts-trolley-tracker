from google.transit import gtfs_realtime_pb2

DEBUG = False

def create_feed(raw_data: bytes) -> gtfs_realtime_pb2.FeedMessage:
    feed = gtfs_realtime_pb2.FeedMessage()
    feed.ParseFromString(raw_data)

    return feed

def get_entities(feed: gtfs_realtime_pb2.FeedMessage) -> list[dict]:
    result = []
    routes = ['510', '535', '530', '520']

    for entity in feed.entity:
        v = entity.vehicle
        route_id = v.trip.route_id

        if route_id in routes:
            vehicle = {
                "id": int(v.vehicle.id),
                "route_id": int(v.trip.route_id),
                "trip_id": int(v.trip.trip_id),
                "lat": float(v.position.latitude),
                "lon": float(v.position.longitude),
            }
            result.append(vehicle)
            if(DEBUG): print(vehicle)
    if(DEBUG): print(f"Total result size: {len(result)}")

    return result

        
