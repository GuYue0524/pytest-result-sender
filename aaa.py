import requests


url='https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=ec3ae5e8-de15-40b4-8b42-877756c4a6cc'

content="""
pytest自动化测试结果

测试时间:xxxxxxxxx<br/>
用例数量:100<br/>
执行时长:50s<br/>
测试通过:<font color='green'>2</font><br/>
测试失败:<font color='red'>1</font><br/>
测试通过率:66.67%<br/>

测试报告地址:www.baidu.com"""

data={
    "msgtype": "markdown",
    "markdown": {"content":content}
}
requests.post(url,json=data)