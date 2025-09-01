#!/usr/bin/env python3
import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("FIREBASE_API_KEY")
EMAIL = os.getenv("FIREBASE_EMAIL")
PASSWORD = os.getenv("FIREBASE_PASSWORD")

IDENTITY_URL = f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={API_KEY}"
BASE_URL = "https://us-central1-omnicheck-app.cloudfunctions.net"

def get_token():
    payload = {
        "email": EMAIL,
        "password": PASSWORD,
        "returnSecureToken": True
    }
    r = requests.post(IDENTITY_URL, json=payload)
    r.raise_for_status()
    data = r.json()
    return data["idToken"]

def call_endpoint(path, token, params=None):
    headers = {"Authorization": f"Bearer {token}"}
    url = f"{BASE_URL}/{path}"
    t0 = time.time()
    r = requests.get(url, headers=headers, params=params or {})
    elapsed = round((time.time() - t0) * 1000)
    print(f"{path} -> {r.status_code} in {elapsed}ms")

def main():
    token = get_token()
    call_endpoint("search_products", token, {"id": "V8Nbi14S6ncwWmrPvjAH"})
    call_endpoint("get_filter_categories", token)
    call_endpoint("get_favorites", token)
    call_endpoint("get_search_history", token)
    call_endpoint("get_user_agreements", token)

if __name__ == "__main__":
    main()
