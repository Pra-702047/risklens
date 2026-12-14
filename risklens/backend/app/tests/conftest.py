"""
Pytest fixtures. For Firestore-backed tests, use the Firebase Emulator
Suite (firebase emulators:start --only firestore) and point
FIREBASE_CREDENTIALS_PATH / project ID at the emulator rather than
hitting a live project during CI.
"""
import pytest
from fastapi.testclient import TestClient
from main import app


@pytest.fixture
def client():
    return TestClient(app)
