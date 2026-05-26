import pytest
from core.client import ApiClient
from core.assertions import Assertions
from core.data_loader import load_yaml


def pytest_addoption(parser):
    parser.addoption("--env", action="store", default="test", help="运行环境：test/uat/prod")

@pytest.fixture(scope="session")
def env_config(pytestconfig):
    env = pytestconfig.getoption("--env")
    all_env = load_yaml("config/env.yaml")
    return all_env[env]


@pytest.fixture(scope="session")
def api_client(env_config):
    return ApiClient(
        base_url=env_config["base_url"],
        headers = env_config.get("headers",{})
    )

@pytest.fixture(scope="session")
def assertions():
    return Assertions()