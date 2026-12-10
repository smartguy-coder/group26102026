"""Basic connection example.
"""
import datetime

import redis

import settings

redis_client = redis.Redis(
    host=settings.REDIS_HOST,
    port=settings.REDIS_PORT,
    decode_responses=True,
    username=settings.REDIS_USERNAME,
    password=settings.REDIS_PASSWORD,
)


# CREATE + UPDATE
# ----strings
# success = redis_client.set('foo45654656565', 222)
# print(success)
# redis_client.set('myKeyTTL', 'secret temporary data 1', ex=30)
# redis_client.set('salePromoCode:23', 'dgdfkgkdfgkuugkdfgh6354dfg', exat=datetime.datetime(year=2027, day=1, month=1))

# -----list
# redis_client.lpush('list-key', 'value1')
# redis_client.lpush('list-key', 'value2')
# redis_client.rpush('list-key', 'value3 rright')
# redis_client.rpush('list-key', 'value3 rright', 'dgfdg', 'fgfdgf')
# redis_client.expire('list-key', 5000)

# ------dict
# recipe = {'milk': 500, 'sugar': 100}
# redis_client.hset('recipe:cake', mapping=recipe)
# recipe = {'milk': 1000}
# redis_client.hset('recipe:cake', mapping=recipe)
# redis_client.expire('recipe:cake', 3605)

# --------counter
# redis_client.incr('movie:cars_1', 1)
# redis_client.incr('movie:cars_2', 1)
# redis_client.incrby('movie:cars_2', 1000)

#  READ
# -----strings
# string_data = redis_client.get('foo45654656565')
# print(string_data, type(string_data))

# ------lists
# [0, 1, 21]
# list_data = redis_client.lrange('list-key', start=0, end=2)
# list_data = redis_client.lrange('list-key', start=0, end=-1)
# print(list_data, type(list_data))

# -------dict
# extracted_recipe = redis_client.hgetall('recipe:cake')
# extracted_recipe = redis_client.hget('recipe:cake', 'sugar')
# print(extracted_recipe)

# DELETE
# redis_client.delete('movie:cars_1', 'list-key')
