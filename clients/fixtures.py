# https://intellij-support.jetbrains.com/hc/en-us/community/posts/12897247432338-PyCharm-unable-to-find-fixtures-in-conftest-py
from pathlib import Path
from typing import (
    Any,
)

import pytest
from _pytest.config import Parser
from vyper import v
import clients.http.common_service as common_service

options = ("service.common_service_search_api",)


@pytest.fixture(scope="session", autouse=True)
def set_config(request: Any) -> None:
    """
    Вычитываем значения для переменных окружения из файла конфига
    :param request:
    :return:
    """
    config = Path(__file__).parent.parent.joinpath("config")
    print(config)
    config_name = request.config.getoption("--env")
    v.set_config_name(config_name)
    v.add_config_path(config)
    v.read_in_config()
    for option in options:
        v.set(option, request.config.getoption(f"--{option}"))


def pytest_addoption(parser: Parser) -> None:
    """
     Создаем переменные в коружении, с которыми хотим работать
    :param parser:
    :return:
    """
    parser.addoption("--env", action="store", default="stg", help="run stg")
    for option in options:
        parser.addoption(f"--{option}", action="store", default=None)


@pytest.fixture
def common_service_search_api() -> common_service.SearchApi:
    configuration = common_service.Configuration(host=v.get("service.common_service_search_api"))
    api_client = common_service.ApiClient(configuration=configuration)
    return common_service.SearchApi(api_client=api_client)
