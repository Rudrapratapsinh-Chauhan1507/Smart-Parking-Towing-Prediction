# auth_mappls.py
import requests, os
from dotenv import load_dotenv

load_dotenv()

def get_token():
    r = requests.post(
        "https://outpost.mappls.com/api/security/oauth/token",
        data={
            "grant_type":    "client_credentials",
            "client_id":     os.getenv("MAPPLS_CLIENT_ID"),
            "client_secret": os.getenv("MAPPLS_CLIENT_SECRET"),
        }
    )
    r.raise_for_status()
    token = r.json()["access_token"]
    print(f"Token OK: {token[:20]}...")
    return token

if __name__ == "__main__":
    token = get_token()
    print("Auth successful!")