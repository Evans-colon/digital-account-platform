import requests
import json
import time
from decimal import Decimal

BASE_URL = "http://localhost:8000"
HEADERS = {'Content-Type': 'application/json'}

def print_result(step, response):
    print(f"--- {step} ---")
    print(f"Status: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except:
        print(f"Response: {response.text}")
    print("\n")

def run_scenario():
    # 1. Register User A
    user_a = {
        "username": "alice",
        "password": "password123",
        "email": "alice@example.com"
    }
    resp = requests.post(f"{BASE_URL}/api/accounts/register/", json=user_a, headers=HEADERS)
    print_result("Register Alice", resp)
    if resp.status_code != 201:
        return
    
    account_a = resp.json()['account_number']
    formatted_balance_a = resp.json()['balance']

    # 2. Register User B
    user_b = {
        "username": "bob",
        "password": "password123",
        "email": "bob@example.com"
    }
    resp = requests.post(f"{BASE_URL}/api/accounts/register/", json=user_b, headers=HEADERS)
    print_result("Register Bob", resp)
    if resp.status_code != 201:
        return
    
    account_b = resp.json()['account_number']

    # Auth headers
    auth_a = (user_a['username'], user_a['password'])
    auth_b = (user_b['username'], user_b['password'])

    # 3. Deposit to Alice
    deposit_data = {"amount": "100.00"}
    resp = requests.post(f"{BASE_URL}/api/transactions/deposit/", json=deposit_data, headers=HEADERS, auth=auth_a)
    print_result("Deposit 100 to Alice", resp)

    # 4. Transfer Alice -> Bob
    transfer_data = {
        "receiver_account_number": account_b,
        "amount": "40.00"
    }
    resp = requests.post(f"{BASE_URL}/api/transactions/transfer/", json=transfer_data, headers=HEADERS, auth=auth_a)
    print_result("Transfer 40 Alice -> Bob", resp)

    # 5. Check Balances
    # Alice
    resp = requests.get(f"{BASE_URL}/api/accounts/me/", headers=HEADERS, auth=auth_a)
    print_result("Check Alice Balance", resp)
    
    # Bob
    resp = requests.get(f"{BASE_URL}/api/accounts/me/", headers=HEADERS, auth=auth_b)
    print_result("Check Bob Balance", resp)

if __name__ == "__main__":
    # Wait for server to start
    print("Waiting for server...")
    time.sleep(5) 
    try:
        run_scenario()
    except Exception as e:
        print(f"Error: {e}")
