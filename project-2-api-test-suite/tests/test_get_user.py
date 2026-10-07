
def test_get_user_returns_200(client):
    response = client.get_user(2)
    assert response.status_code == 200
    body = response.json()
    assert body ["data"]["id"] == 2


def test_get_user_returns_404(client):
    response = client.get_user(999999)
    assert response.status_code == 404
    

