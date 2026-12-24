from app import app


def test_landing_page():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"Flask" in response.data
