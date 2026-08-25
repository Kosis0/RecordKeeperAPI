import sys
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def run_tests():
    print("=" * 60)
    print("[TEST] RUNNING COMPREHENSIVE RECORD KEEPING API TESTS")
    print("=" * 60)

    # 1. Health check
    res = client.get("/")
    assert res.status_code == 200, f"Root failed: {res.text}"
    print("[PASS] 1. Root & Health Check: OK")

    # 2. Register user
    test_email = "testuser@example.com"
    test_password = "SecurePassword123!"
    res = client.post("/api/auth/register", json={"email": test_email, "password": test_password})
    if res.status_code == 400:
        print("[INFO] User already registered, proceeding to login...")
    else:
        assert res.status_code == 201, f"Registration failed: {res.text}"
        print("[PASS] 2. User Registration (Bcrypt Hashing): OK")

    # 3. Login to get JWT Bearer Token
    res = client.post("/api/auth/login", data={"username": test_email, "password": test_password})
    assert res.status_code == 200, f"Login failed: {res.text}"
    token_data = res.json()
    assert "access_token" in token_data, "No access_token returned"
    token = token_data["access_token"]
    print(f"[PASS] 3. Login & JWT Generation: OK (Token: {token[:20]}...)")

    headers = {"Authorization": f"Bearer {token}"}

    # 4. Test Unauthenticated access (Missing Token) -> Should be 401
    unauth_res = client.get("/api/records")
    assert unauth_res.status_code == 401, f"Expected 401 for unauthenticated request, got {unauth_res.status_code}"
    print("[PASS] 4. Security Check (Missing token returns 401 Unauthorized): OK")

    # 5. Create Record (POST)
    record_payload = {
        "title": "Cloud Server Monthly Subscription",
        "category": "Infrastructure",
        "description": "Monthly hosting cost on Google Cloud Platform",
        "amount": 49.99
    }
    create_res = client.post("/api/records", json=record_payload, headers=headers)
    assert create_res.status_code == 201, f"Create record failed: {create_res.text}"
    record = create_res.json()
    record_id = record["id"]
    print(f"[PASS] 5. Create Record (POST): OK (Created Record #{record_id})")

    # 6. Read All Records (GET)
    get_all_res = client.get("/api/records", headers=headers)
    assert get_all_res.status_code == 200, f"Get all failed: {get_all_res.text}"
    records = get_all_res.json()
    assert len(records) > 0, "Expected at least 1 record"
    print(f"[PASS] 6. Read All Records (GET): OK (Retrieved {len(records)} records)")

    # 7. Update Record (PUT)
    update_payload = {
        "amount": 59.99,
        "description": "Updated monthly GCP server cost"
    }
    update_res = client.put(f"/api/records/{record_id}", json=update_payload, headers=headers)
    assert update_res.status_code == 200, f"Update record failed: {update_res.text}"
    updated = update_res.json()
    assert updated["amount"] == 59.99, "Amount did not update"
    print("[PASS] 7. Update Record (PUT): OK (Amount updated to .99)")

    # 8. Delete Record (DELETE)
    delete_res = client.delete(f"/api/records/{record_id}", headers=headers)
    assert delete_res.status_code == 200, f"Delete record failed: {delete_res.text}"
    print(f"[PASS] 8. Delete Record (DELETE): OK (Deleted Record #{record_id})")

    # 9. Verify Deletion
    check_deleted = client.get(f"/api/records/{record_id}", headers=headers)
    assert check_deleted.status_code == 404, "Expected 404 for deleted record"
    print("[PASS] 9. Verification (Deleted record returns 404 Not Found): OK")

    print("=" * 60)
    print(">>> ALL TESTS PASSED SUCCESSFULLY! 100% WORKING! <<<")
    print("=" * 60)

if __name__ == "__main__":
    run_tests()
