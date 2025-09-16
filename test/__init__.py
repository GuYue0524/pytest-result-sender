from datetime import datetime
# 在 conftest.py 中

def pytest_configure(config):
    """在Pytest配置初始化之后、测试集合之前执行。"""
    print("pytest_configure: 配置初始化完成")

def pytest_sessionstart(session):
    """在测试集合完成后、测试执行开始前执行。"""
    print("pytest_sessionstart: 测试会话开始")

def pytest_sessionfinish(session, exitstatus):
    """在整个测试运行结束后执行，比 pytest_unconfigure 早一步。"""
    print("pytest_sessionfinish: 测试会话结束")

def pytest_unconfigure(config):
    """在Pytest退出前的最后一步执行。"""
    print(f"{datetime.now()} pytest_unconfigure: pytest执行结束，即将退出")