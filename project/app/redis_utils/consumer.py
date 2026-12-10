import time
from redis_utils.client import redis_client

subscriber = redis_client.pubsub()
subscriber.subscribe('weather_lviv', 'weather_kyiv')
subscriber.subscribe('news')

for message in subscriber.listen():
    print(message)
