import pytest
import requests
from api_client import APIClient

@pytest.fixture()
def client():
    return APIClient("https://reqres.in/api")

@pytest.fixture(scope="module")
def auth_token():
    response = requests.post(
        "https://reqres.in/api/login" , 
        json= {"email": "eve.holt@reqres.in", "password": "cityslicka"}
        )
    token = response.json()["token"]
    return token

@pytest.fixture(scope="module")
def auth_headers(auth_token):
    return {"Authorization" : f"Bearer {auth_token}"}
              
              