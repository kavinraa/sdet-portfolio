
def test_update_user_returns_200(client):
    response = client.update_user(2 , {"name" : "Bruce Wayne" , "quote" : "Never Give Up"})
    assert response.status_code == 200
    body = response.json()
    assert "updatedAt" in body
    assert body["name"] == "Bruce Wayne"
    assert body["quote"] == "Never Give Up"


def test_delete_user_returns_204(client):
    response = client.delete_user(2)
    assert response.status_code == 204
    
def test_update_user_nonexistent_id_returns_200(client):
    # reqres.in has no real persistence layer — PUT doesn't validate that the
    # ID exists before "updating" it, it just echoes the payload back with a
    # fake updatedAt. A real API with an actual users table would 404 here.
    # This test documents that limitation rather than assuming ideal behavior.
    response = client.update_user(999999 , {"name" : "Kavin" , "role" : "Dark Knight"} )
    assert response.status_code == 200

def test_delete_user_twice_returns_204(client):
    # reqres.in has no real persistence layer — it doesn't track that user 2
    # was already deleted, so a second delete just returns 204 again rather
    # than 410 Gone or 404. A real API with actual state would likely 410 here.
    client.delete_user(2)
    response = client.delete_user(2)
    assert response.status_code == 204
