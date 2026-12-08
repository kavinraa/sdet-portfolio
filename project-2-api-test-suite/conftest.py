import pytest
import requests
from api_client import APIClient
from config import Config

@pytest.fixture()
def client():
    return APIClient(Config.BASE_URL , Config.API_KEY)

@pytest.fixture(scope="module")
def auth_token():
    response = requests.post(
        "https://reqres.in/api/login" , 
        json= {"email": "eve.holt@reqres.in", "password": "cityslicka"},
        headers = {"x-api-key" : Config.API_KEY}
        )
    token = response.json()["token"]
    return token

@pytest.fixture(scope="module")
def auth_headers(auth_token):
    return {"Authorization" : f"Bearer {auth_token}"}
              
              