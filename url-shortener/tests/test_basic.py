import pytest
from app.main import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_check(client):
    response = client.get('/')
    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"

def test_shorten_url(client):
    res = client.post("/api/shorten", json={"url": "https://example.com"})
    assert res.status_code == 200
    data = res.get_json()
    assert "short_code" in data

def test_redirect(client):
    res = client.post("/api/shorten", json={"url": "https://example.com/test"})
    short_code = res.get_json()["short_code"]

    redirect_response = client.get(f"/{short_code}", follow_redirects=False)
    assert redirect_response.status_code == 302

def test_invalid_url(client):
    res = client.post("/api/shorten", json={"url": "invalid-url"})
    assert res.status_code == 400

def test_stats(client):
    res = client.post("/api/shorten", json={"url": "https://example.com/track"})
    short_code = res.get_json()["short_code"]

    client.get(f"/{short_code}")
    stats_response = client.get(f"/api/stats/{short_code}")
    assert stats_response.status_code == 200
    stats_data = stats_response.get_json()
    assert stats_data["clicks"] == 1
