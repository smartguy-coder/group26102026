import time
from redis_utils.client import redis_client

for pub in range(0, 100):
    time.sleep(0.5)
    redis_client.publish('weather_lviv', f'message {pub}')