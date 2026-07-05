import requests
from requests_toolbelt.multipart.encoder import MultipartEncoder
from data.urls import BASE_URL, UPDATE
from data.test_data import updated_listing_data
from data.response_messages import UPDATE_OTHER_USER_ERROR


class TestUpdateAd:

    def test_update_listing(self, created_listing):

        data = updated_listing_data()

        multipart_data = MultipartEncoder(fields=data)

        response = requests.patch(
            BASE_URL + UPDATE + str(created_listing["id"]),
            data=multipart_data,
            headers={
                "Content-Type": multipart_data.content_type,
                "Authorization": f"Bearer {created_listing['token']}"
            },
            verify=False
        )

        response_body = response.json()

        assert response.status_code == 200
        assert response_body["name"] == data["name"]
        assert response_body["price"] == int(data["price"])

    def test_update_other_user_listing(self, created_listing, second_user):
        
        data = updated_listing_data()

        multipart_data = MultipartEncoder(fields=data)

        response = requests.patch(
            BASE_URL + UPDATE + str(created_listing["id"]),
            data=multipart_data,
            headers={
                "Content-Type": multipart_data.content_type,
                "Authorization": f"Bearer {second_user['token']}"
            },
            verify=False
        )

        response_body = response.json()

        assert response.status_code == 401
        assert response_body["message"] == UPDATE_OTHER_USER_ERROR
    