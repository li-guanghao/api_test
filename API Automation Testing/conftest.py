import pytest
import yaml
from core.client import ApiClient
from core.assertions import Assertions

@pytest.fixture(scope="session")
def config():
    with open("config/config.yaml","r",encoding="utf-8") as f:
        return yaml.safe_load(f)
    
@pytest.fixture(scope="session")
def api_client():
    return ApiClient(
        base_url=config["base_url"],
        headers=config["headers"]
    )
@pytest.fixture(scope="session")
def assertions():
    return Assertions()
