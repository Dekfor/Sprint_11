import pytest, requests
from requests_toolbelt.multipart.encoder import MultipartEncoder

from data.urls import BASE_URL, SIGN_UP, CREATE
from data.test_data import registration_data, listing_data


@pytest.fixture
def registered_user():
    
    body = registration_data()
    response = requests.post(
        BASE_URL + SIGN_UP,
        json=body,
        verify=False
    )

    response_body = response.json()
    return {
        "email": body["email"],
        "password": body["password"],
        "token": response_body["access_token"]["access_token"],
        "user_id": response_body["user"]["id"]
    }


@pytest.fixture
def created_listing(registered_user):

    token = registered_user["token"]
    data = listing_data()

    multipart_data = MultipartEncoder(fields=data)

    response = requests.post(
        BASE_URL + CREATE,
        data=multipart_data,
        headers={
            "Content-Type": multipart_data.content_type,
            "Authorization": f"Bearer {token}"
        },
        verify=False
    )

    return {
        "id": response.json()["id"],
        "token": token
    }

@pytest.fixture
def second_user():

    body = registration_data()
    response = requests.post(
        BASE_URL + SIGN_UP,
        json=body,
        verify=False
    )

    response_body = response.json()
    return {
        "email": body["email"],
        "password": body["password"],
        "token": response_body["access_token"]["access_token"]
    }
