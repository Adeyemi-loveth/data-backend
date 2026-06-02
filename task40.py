##Implement JWT authentication manually with PyJWT: sign, verify, decode. No Flask extension yet
import jwt
import os
import datetime
SECRET_KEY = os.environ.get("JWT_SECRET_KEY", "fallback_dev_key_change_in_production")
ALGORITHM = "HS256"
def create_token(user_id):
    payload = {
        "user_id": user_id,
        "exp": datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1),
        "iat": datetime.datetime.now(datetime.timezone.utc)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(token):
    try:
        decoded_payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return decoded_payload 
    except jwt.ExpiredSignatureError:
        return "Token has expired"
    except jwt.InvalidTokenError:
        return "Invalid token"

if __name__ == "__main__":
    token = create_token(user_id=42)
    header = jwt.get_unverified_header(token)
    unverified_payload = jwt.decode(token, options={"verify_signature": False},
                                    algorithms=[ALGORITHM])
    print(f"Token:{token}")
    print(f"Header:{header}")
    print(f"Unverified payload:{unverified_payload}")
    
    expired_payload = {
        "user_id": 99,
        "exp": datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=1),
        "iat": datetime.datetime.now(datetime.timezone.utc)
    }
    expired_token = jwt.encode(expired_payload, SECRET_KEY, algorithm=ALGORITHM)
    print(f"Expired token result:\n{verify_token(expired_token)}")
