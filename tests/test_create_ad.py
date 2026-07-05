import requests
from requests_toolbelt.multipart.encoder import MultipartEncoder
from data.urls import BASE_URL, CREATE
from data.test_data import listing_data


class TestCreateAd:

    def test_create_listing(self, registered_user):
        
        data = listing_data()

        multipart_data = MultipartEncoder(fields=data)

        response = requests.post(
            BASE_URL + CREATE,
            data=multipart_data,
            headers={
                "Content-Type": multipart_data.content_type,
                "Authorization": f"Bearer {registered_user['token']}"
            },
            verify=False
        )

        response_body = response.json()

        assert response.status_code == 201
        assert response_body["name"] == data["name"]
        assert response_body["city"] == data["city"]
    
        