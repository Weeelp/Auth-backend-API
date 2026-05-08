import requests
import random
import string

BASE_URL = "http://127.0.0.1:8000/api"
RANDOM_PREFIX = ''.join(random.choices(string.ascii_lowercase + string.digits, k=4))
EMAIL = f"tester_{RANDOM_PREFIX}@example.com"
PASSWORD = "password123"

def print_divider():
    print("-" * 60)

def run_test():
    print_divider()
    print(f"SYSTEM INTEGRATION TEST | TARGET: {BASE_URL}")
    print(f"TESTING IDENTITY: {EMAIL}")
    print_divider()

    # 1. Регистрация
    print("[1/5] Executing user registration...")
    reg_data = {
        "email": EMAIL,
        "first_name": "Test",
        "last_name": "User",
        "password": PASSWORD,
        "password_confirm": PASSWORD
    }
    r = requests.post(f"{BASE_URL}/auth/register/", json=reg_data)
    if r.status_code == 201:
        print(f"SUCCESS: Account created (HTTP 201)")
    else:
        print(f"FAILURE: Registration failed (HTTP {r.status_code})")
        return

    # 2. Логин
    print("[2/5] Initializing authentication flow...")
    login_data = {"email": EMAIL, "password": PASSWORD}
    r = requests.post(f"{BASE_URL}/auth/login/", json=login_data)
    
    if r.status_code == 200:
        token = r.json().get('token')
        print(f"SUCCESS: JWT token acquired")
    else:
        print(f"FAILURE: Authentication failed (HTTP {r.status_code})")
        return

    headers = {"Authorization": f"Bearer {token}"}

    # 3. Проверка на 401 Unauthorized
    print("[3/5] Verifying 401 Unauthorized state...")
    r_401 = requests.get(f"{BASE_URL}/business/secret/")
    print(f"RESULT: Status {r_401.status_code} (Expected: 401)")

    # 4. Проверка идентификации через Middleware
    print("[4/5] Verifying user identification via Middleware...")
    r_200 = requests.get(f"{BASE_URL}/business/secret/", headers=headers)
    if r_200.status_code == 200:
        print(f"RESULT: {r_200.json().get('data')}")
    else:
        print(f"FAILURE: Identification failed (HTTP {r_200.status_code})")

    # 5. Проверка прав доступа RBAC (403 Forbidden)
    print("[5/5] Verifying 403 Forbidden state (RBAC)...")
    r_403 = requests.delete(f"{BASE_URL}/business/goods/", headers=headers)
    print(f"RESULT: Status {r_403.status_code} (Expected: 403 for default role)")

    print_divider()
    print("INTEGRATION TESTING COMPLETE")
    print_divider()

if __name__ == "__main__":
    try:
        run_test()
    except requests.exceptions.ConnectionError:
        print("CRITICAL ERROR: Connection refused. Ensure server is running on port 8000.")
    except Exception as e:
        print(f"CRITICAL ERROR: {str(e)}")
