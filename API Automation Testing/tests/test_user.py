import pytest
from api.user_api import UserApi

@pytest.mark.api
def test_get_user(api_client,assertions):
    user_api = UserApi(api_client)
    response = user_api.get_user(1)

    assertions.assert_status_code(response,200)
    assertions.assert_json_key(response,["id","name","email"])
