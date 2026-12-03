import time

import jwt
import datetime

JWT_SECRET = 'lkjdfjhbfgbklf565555555555555555555555555555555555gbkhjklhkjfgbhkjhkh'
ALGORITHM = "HS512"


now = datetime.datetime.now(datetime.UTC)

payload = {
    "sub": "drghhhhhhhhhhrfgh@gmail.com",
    "iat": now,
    "exp": now + datetime.timedelta(seconds=5),

    "user_name": "Vasyl",
}


encode_token = jwt.encode(
    payload=payload,
    key=JWT_SECRET,
    algorithm=ALGORITHM,
)

time.sleep(4)

print(encode_token)
# eyJhbGciOiJIUzUxMiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI0NTQ1QGdtYWlsLmNvbSIsImlhdCI6MTc5NjMyMjM5OSwiZXhwIjoxODUxODc3OTU0LCJ1c2VyX25hbWUiOiJWYXN5bCIsImFnZSI6MTgsImlzX2Nvb2xfZ3V5Ijp0cnVlfQ.MqvDQ1AUXJCzaGLGsOoJbEkTZfnXzHea4rEIKsF1yjGOPrzkfSQ_Y1qnwF6VijE-jW25ZUeTuuyeFydOhg_pew

fake_secret = 'kfdhgkjdh'
decode_data = jwt.decode(
    jwt=encode_token,
    key="JWT_SECRET",
    algorithms=[ALGORITHM],
    # options={
            # "verify_signature": True,
            # "verify_exp": True,
            # "verify_nbf": True,
            # "verify_iat": True,
            # "verify_aud": True,
            # "verify_iss": True,
            # "verify_sub": True,
            # "verify_jti": True,
            # "require": [],
            # "strict_aud": False,
            # "enforce_minimum_key_length": False,
        # }
)
# print(payload)
print(decode_data)