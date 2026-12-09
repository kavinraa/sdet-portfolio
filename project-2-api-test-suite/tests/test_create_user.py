from builders import UserDataBuilder 

def test_create_user_returns_201(client):
    response = client.create_user({"name" : "Bruce Wayne" , "alter ego" : "Batman" })
    assert response.status_code == 201
    body = response.json()
    assert body["name"] == "Bruce Wayne"
    assert body["alter ego"] == "Batman"
    assert "id" in body
    assert "createdAt" in body

def test_create_user_with_empty_payload(client):
    response = client.create_user({})
    assert response.status_code == 201
    body = response.json()
    assert "name" not in body
    assert "job" not in body
    assert "id" in body
    assert "createdAt" in body
    print(response.status_code , response.json())


def test_create_user_with_wrong_type_for_name(client):
    response = client.create_user({"name": 12345, "job": "leader"})
    body = response.json()
    assert response.status_code == 201
    assert body["name"] == 12345
    assert isinstance(body["name"] , int)
    print(isinstance(response.json()["name"] , int))

def test_create_user(client):
    builder_data = UserDataBuilder().with_name("Kavin").with_job("Senior SDET").build()
    response = client.create_user(builder_data)
    assert response.status_code == 201