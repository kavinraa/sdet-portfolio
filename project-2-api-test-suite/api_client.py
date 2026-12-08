import requests

class APIClient:
    def __init__(self, base_url , api_key = None):
        self.base_url = base_url
        self.headers = {"x-api-key" : api_key} if api_key else {}

    def get_user(self, user_id):
        url = f"{self.base_url}/users/{user_id}"
        response = requests.get(url, headers = self.headers)
        return response

    def create_user(self, user_data):
        url = f"{self.base_url}/users"
        response = requests.post(url, json = user_data, headers = self.headers)
        return response

    def update_user(self, user_id , user_data):
        url = f"{self.base_url}/users/{user_id}"
        response = requests.put(url, json = user_data, headers = self.headers)
        return response

    def delete_user(self, user_id):
        url = f"{self.base_url}/users/{user_id}"
        response = requests.delete(url, headers = self.headers)
        return response

    def __repr__(self):
        return f"<APIClient base_url={self.base_url}>"


# client = APIClient("https://reqres.in/api")
# print(client)
# result = client.create_user({"name" : "Morpheus" , "job" : "leader"})
# print(result.status_code)

# result = client.get_user(2)
# print(result.json())

# print(result.json()["data"]["id"])