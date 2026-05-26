import json
import pytest

class Assertions:
    @staticmethod
    def assert_status_code(response,expected_code):
        assert response.status_code == expected_code,(
            f"状态码不正确，期望{expected_code},实际{response.status_code}"
        )
    @staticmethod
    def assert_json_key(response,keys):
        try:
            data = response.json()
        except json.JSONDecodeError:
            pytest.fail("响应不是合法的json")
        for key in keys:
            assert key in data,f"响应中缺少字段：{key}"