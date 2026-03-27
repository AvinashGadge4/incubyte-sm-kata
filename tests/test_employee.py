from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_employee():
    response = client.post("/employees", json={
        "full_name": "Avinash",
        "job_title": "Software Engineer",
        "country": "India",
        "salary": 10000
    })

    assert response.status_code == 200
    data = response.json()
    assert data["full_name"] == "Avinash"
    assert "id" in data


def test_get_all_employees():
    response = client.get("/employees")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_salary_calculation_india():
    
    create_response = client.post("/employees", json={
        "full_name": "Test User",
        "job_title": "Developer",
        "country": "India",
        "salary": 10000
    })

    emp_id = create_response.json()["id"]

    
    response = client.get(f"/salary/{emp_id}")

    assert response.status_code == 200
    data = response.json()

    assert data["gross_salary"] == 10000
    assert data["net_salary"] == 9000
    assert data["deduction"] == 1000