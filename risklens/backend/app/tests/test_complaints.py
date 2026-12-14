"""
Requires the Firestore emulator running locally.
Run: firebase emulators:start --only firestore
"""
def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

# TODO: test_submit_complaint_creates_ticket_id -- needs emulator + auth token fixture
