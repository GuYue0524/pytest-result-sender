import configparser
from pathlib import Path

import pytest

from pytest_result_sender import plugin

pytest_plugins = "pytester"


@pytest.fixture(autouse=True)
def mock():
    back_data = plugin.data
    plugin.data = {"passed": 0, "failed": 0}
    # 创建一个测试环境
    yield
    # 恢复环境
    plugin.data = back_data


@pytest.mark.parametrize("send_when", ["every", "on_fail"])
def test_send_when(send_when, pytester: pytest.Pytester, tmp_path):
    config_path = tmp_path.joinpath("pytest.ini")
    # 修复：移除多行字符串中的缩进
    config_path.write_text(
        f"""[pytest]
send_when={send_when}
send_api=http://baidu.com
"""
    )

    config = pytester.parseconfig(config_path)
    assert config.getini("send_when") == send_when

    pytester.makepyfile(  # 构造一个测试全部通过的用例
        """
        def test_pass():
            ...
        """
    )

    pytester.runpytest("-c", str(config_path))

    print(plugin.data)

    if send_when == "every":
        assert plugin.data["send_done"] == 1


@pytest.mark.parametrize("send_api", ["http://baidu.com", ""])
def test_send_api(send_api, pytester: pytest.Pytester, tmp_path):
    config_path = tmp_path.joinpath("pytest.ini")
    # 同样修复 send_api 测试中的格式
    config_path.write_text(
        f"""
[pytest]
send_when=every
send_api={send_api}
    """
    )

    config = pytester.parseconfig(config_path)
    assert config.getini("send_api") == send_api

    pytester.makepyfile(  # 构造一个测试全部通过的用例
        """
        def test_pass():
            ...
        """
    )

    pytester.runpytest("-c", str(config_path))

    if send_api:
        assert plugin.data["send_done"] == 1
    else:
        assert plugin.data.get("send_done") is None
