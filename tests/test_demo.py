from fastapi import FastAPI
from fastapi.testclient import TestClient

demoapp = FastAPI()

@demoapp.get("/")
def demo_home():
    return {"message": "Hello World"}


client = TestClient(demoapp)

def test_demo_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}
