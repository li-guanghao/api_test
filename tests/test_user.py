import pytest
from api.user_api import UserApi
from core.data_loader import load_yaml

test_data = load_yaml("data/user.yaml")["get_user"]

@pytest.mark.api
@pytest.mark.parametrize("case",test_data, ids = [c["case_name"]for c in test_data])
def test_get_user(api_client,assertions, case):
    user_api = UserApi(api_client)

    user_id = case["request"]["user_id"]

    resp = user_api.get_user(user_id)

    assertions.assert_status_code(resp,case["expected"]["status"])
    assertions.assert_json_keys(resp,case["expected"]["keys"])
