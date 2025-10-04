import jwt

headers = {
    'alg': 'HS256',
    'type': 'JWT'
}

payload = {
    'username': 'test_user',
    'email': 'tester@gmail.com',
    'is_active': False
}

secret_key = 'secret_1234'

encoded_token = jwt.encode(headers= headers, payload=payload, key=secret_key)
print(encoded_token)

try:
    decoded_token = jwt.decode(encoded_token, secret_key, algorithms=['HS256'])
    print(decoded_token)
except jwt.InvalidTokenError:
    print('Invalid token')
except jwt.DecodeError:
    print('decode error')