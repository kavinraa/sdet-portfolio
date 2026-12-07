import requests


def test_auth_token_fixture_works(auth_token):
    assert auth_token is not None
    assert isinstance(auth_token , str)
    assert len(auth_token) > 0

def test_auth_header_fixture_works(auth_headers):           #unit test style - validating the auth header fixture
    assert "Authorization" in auth_headers
    assert auth_headers["Authorization"].startswith("Bearer ")

def test_get_user_with_mismatched_auth_header(client, auth_headers):
    # reqres.in's legacy /api/users endpoint rejects a Bearer token
    # from /api/login (a legacy fixture token, not a real App Users session token)
    response = requests.get(f"{client.base_url}/users/2", headers=auth_headers)
    assert response.status_code == 401