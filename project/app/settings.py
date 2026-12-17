import os
from dotenv import load_dotenv

load_dotenv()

JWT_SECRET = os.getenv('JWT_SECRET_DATA')

# print(os.environ.items())

REDIS_HOST=os.getenv('REDIS_HOST')
REDIS_PORT=os.getenv('REDIS_PORT')
REDIS_USERNAME=os.getenv('REDIS_USERNAME')
REDIS_PASSWORD=os.getenv('REDIS_PASSWORD')

PGHOST=os.getenv('PGHOST')
PGDATABASE=os.getenv('PGDATABASE')
PGUSER=os.getenv('PGUSER')
PGPASSWORD=os.getenv('PGPASSWORD')