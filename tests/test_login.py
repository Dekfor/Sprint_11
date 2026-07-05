import requests
from data.urls import BASE_URL, SIGN_IN
from data.test_data import login_data


class TestLogin:

    def test_success_login(self, registered_user):
        
        body = login_data(registered_user["email"])

        response = requests.post(
            BASE_URL + SIGN_IN,
            json=body,
            verify=False
        )

        response_body = response.json()

        assert response.status_code == 201
        assert response_body["user"]["email"] == registered_user["email"]
        assert "access_token" in response_body["token"]
        