import pytest
from fastapi.testclient import TestClient
from app.main import app
import uuid

client = TestClient(app)

@pytest.fixture(scope="module")
def test_user():
    return {
        "Username": f"test_usr_{uuid.uuid4().hex[:8]}",
        "Email": f"test_{uuid.uuid4().hex[:8]}@example.com",
        "Password": "TestPassword123#",
        "FirstName": "Test",
        "LastName": "User"
    }

def test_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "online"

def test_auth_flow(test_user):
    # 1. Register
    reg_response = client.post("/api/v1/auth/register", json=test_user)
    assert reg_response.status_code == 201
    assert reg_response.json()["Username"] == test_user["Username"]
    
    # 2. Login
    login_data = {
        "Username": test_user["Username"],
        "Password": test_user["Password"]
    }
    login_response = client.post("/api/v1/auth/login", json=login_data)
    assert login_response.status_code == 200
    token = login_response.json()["access_token"]
    assert token is not None
    
    # 3. Get profile (me)
    headers = {"Authorization": f"Bearer {token}"}
    me_response = client.get("/api/v1/auth/me", headers=headers)
    assert me_response.status_code == 200
    assert me_response.json()["Email"] == test_user["Email"]

def test_destinations():
    response = client.get("/api/v1/destinations/popular")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_activities():
    response = client.get("/api/v1/activities")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_trip_flow(test_user):
    login_data = {
        "Username": test_user["Username"],
        "Password": test_user["Password"]
    }
    login_response = client.post("/api/v1/auth/login", json=login_data)
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    trip_data = {
        "Title": "Euro Summer 2026",
        "Description": "Hackathon Demo Trip",
        "StartDate": "2026-09-01",
        "EndDate": "2026-09-15",
        "Budget": 5000.00,
        "Currency": "USD",
        "Visibility": "Private",
        "Status": "Draft"
    }
    trip_response = client.post("/api/v1/trips", json=trip_data, headers=headers)
    assert trip_response.status_code == 201
    trip_id = trip_response.json()["TripId"]
    assert trip_id is not None

    stop_data = {
        "CityId": "city-par-001",
        "StartDate": "2026-09-01",
        "EndDate": "2026-09-07",
        "SortOrder": 1,
        "Notes": "First Stop"
    }
    stop_response = client.post(f"/api/v1/trips/{trip_id}/stops", json=stop_data, headers=headers)
    assert stop_response.status_code == 201
    stop_id = stop_response.json()["StopId"]

    stop2_data = {
        "CityId": "city-rom-002",
        "StartDate": "2026-09-08",
        "EndDate": "2026-09-15",
        "SortOrder": 2,
        "Notes": "Second Stop"
    }
    stop2_response = client.post(f"/api/v1/trips/{trip_id}/stops", json=stop2_data, headers=headers)
    assert stop2_response.status_code == 201

    list_stops_response = client.get(f"/api/v1/trips/{trip_id}/stops", headers=headers)
    assert list_stops_response.status_code == 200
    assert len(list_stops_response.json()) == 2

    del_response = client.delete(f"/api/v1/trips/{trip_id}", headers=headers)
    assert del_response.status_code == 204
