import requests
from data.urls import BASE_URL, DELETE
from data.response_messages import DELETE_SUCCESS


class TestDeleteAd:

    def test_delete_listing(self, created_listing):

        response = requests.delete(
            BASE_URL + DELETE + str(created_listing["id"]),
            headers={
                "Authorization": f"Bearer {created_listing['token']}"
            },
            verify=False
        )

        assert response.status_code == 200
        assert response.json()["message"] == DELETE_SUCCESS
    