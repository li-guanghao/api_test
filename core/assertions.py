import json
import pytest

class Assertions:
    @staticmethod
    def assert_status_code(resp,expected:int):
        assert resp.status_code == expected, (
            f"状态码不符：期望{expected}，实际{resp.status_code},body:{resp.text[:300]}"
        )
    @staticmethod
    def assert_json_keys(resp,keys):
        try:
            data = resp.json()
        except json.JSONDecodeError:
            pytest.fail(f"响应体不是json格式:{resp.text[:300]}")

        for k in keys:
            assert k in data, f"相应缺少字段{k}，实际 keys = {list(data.keys())}"