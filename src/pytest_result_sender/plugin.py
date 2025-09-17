import time
from datetime import datetime, timedelta
import pytest
from _pytest.reports import TestReport
import requests
data = {
    "failed": 0,
    "passed": 0,
}
def pytest_runtest_logreport(report: pytest.TestReport):
    if report.when == 'call':
        print("本次用例测试的结果是",report.outcome)
        data[report.outcome]+=1



def pytest_collection_finish(session):
    #用例加载完后执行，包含了全部用例
    data['total']=len(session.items)

def pytest_configure(config):
    data['start_time'] = datetime.now()
    """在配置初始化后执行"""
    print(f"\n{datetime.now()} pytest执行开始 ")

def pytest_unconfigure(config):
    """在所有测试完成后执行"""
    data['end_time']=datetime.now()
    print(f"\n{datetime.now()} pytest执行结束 ")
    data['duration'] = data['end_time']-data['start_time']
    print(data['duration'])

    #测试成功率
    data['pass_ratio']=data['passed']/data['total']*100
    data['pass_ratio']=f"{data['pass_ratio']:.2f}%"
    url = 'https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=ec3ae5e8-de15-40b4-8b42-877756c4a6cc'
    content = f"""
    pytest自动化测试结果

    测试时间:{data['start_time']}<br/>
    用例数量:{data['total']}<br/>
    执行时长:{data['duration']}<br/>
    测试通过:<font color='green'>{data['passed']}</font><br/>
    测试失败:<font color='red'>{data['failed']}</font><br/>
    测试通过率:{data['pass_ratio']}<br/>

    测试报告地址:www.baidu.com
    """
    data1 = {
        "msgtype": "markdown",
        "markdown": {'content': content}
    }
    requests.post(url, json=data1)



    #测试时间要求
#    assert timedelta(seconds=3)>data['duration']>=timedelta(seconds=2.5)
    #测试数量要求
#    assert data['total']==3
#    assert data['passed']==2
#    assert data['failed']==1
#   print(data['pass_ratio'])
#  assert data['pass_ratio']=='66.67%'




