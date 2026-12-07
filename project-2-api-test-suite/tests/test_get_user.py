from jsonschema import validate
import pytest

user_schema = {
    "type" : "object",
    "properties" : {
        "data" : {
            "type" : "object",
            "properties" : {
                "id" : {"type" : "integer"},
                "email" : {"type" : "string"},
                "first_name" : {"type" : "string"},
                "last_name" : {"type" : "string"},
                "avatar" : {"type" : "string"},
                },
            "required" : ["id" , "email" , "first_name" , "last_name" , "avatar"],
        },
        "support" : {
            "type" : "object",
            "properties" : {
                "url" : {"type" : "string"},
                "text" : {"type" : "string"},
            },
            "required" : ["url" , "text"],
        },
        "_meta" : {
            "type" : "object" ,
            "properties" : {
                "powered_by": {"type" : "string"},
                "docs_url": {"type" : "string"},
                "upgrade_url": {"type" : "string"},
                "example_url": {"type" : "string"},
                "variant": {"type" : "string"},
                "message": {"type" : "string"},
                "cta": {
                    "type" : "object",
                    "properties" : {
                        "label": {"type" : "string"},
                        "url": {"type" : "string"},
                    }
                },
                "context": {"type" : "string"},
            }
        },
    },
    "required": ["data", "support", "_meta"],              
}

@pytest.mark.parametrize("user_id" , [2,3,4])
def test_get_user_multiple_ids(client , user_id):
    response = client.get_user(user_id)
    assert response.status_code == 200  
    assert response.json()["data"]["id"] == user_id

def test_get_user_returns_200(client):
    response = client.get_user(2)
    assert response.status_code == 200
    body = response.json()
    assert body ["data"]["id"] == 2

def test_get_user_returns_404(client):
    response = client.get_user(999999)
    assert response.status_code == 404

def test_get_user_matches_schema(client):
    response = client.get_user(2)
    body = response.json()
    validate(instance=body, schema=user_schema)
    