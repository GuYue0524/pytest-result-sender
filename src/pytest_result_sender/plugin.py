from datetime import datetime


def pytest_unconfigure(config):
    """在所有测试完成后执行"""
    print(f"\n{datetime.now()} pytest执行结束 - 来自 my_pytest_plugin")

def pytest_configure(config):
    """在配置初始化后执行"""
    print("插件已加载：my_pytest_plugin")

# 可以添加更多钩子函数
def pytest_sessionstart(session):
    print("测试会话开始")

def pytest_sessionfinish(session, exitstatus):
    print(f"测试会话结束，退出状态码: {exitstatus}")