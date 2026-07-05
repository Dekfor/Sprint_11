import requests
from data.urls import BASE_URL, SIGN_UP
from data.test_data import registration_data
from data.response_messages import EMAIL_ALREADY_EXISTS


class TestRegistration:

    def test_success_registration(self):
        
        body = registration_data()

        response = requests.post(
            BASE_URL + SIGN_UP,
            json=body,
            verify=False
        )

        response_body = response.json()

        assert response.status_code == 201
        assert response_body["user"]["email"] == body["email"]
        assert "access_token" in response_body["access_token"]

    def test_registration_existing_email(self, registered_user):

        body = {
            "email": registered_user["email"],
            "password": registered_user["password"],
            "submitPassword": registered_user["password"]
        }

        response = requests.post(
            BASE_URL + SIGN_UP,
            json=body,
            verify=False
        )

        assert response.status_code == 400
        assert response.json()["message"] == EMAIL_ALREADY_EXISTS
        