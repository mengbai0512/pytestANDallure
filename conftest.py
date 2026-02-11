# 1、conftest.py是固定写法，不能改变，其实就是pytest的用例配置文件
# 语义：我为我的pytest测试用例配置夹具函数
# 2、里面写各种夹具函数（记住！没有夹具类和夹具方法的哦！）
# 3、写在conftest.py里的夹具函数，在别的测试用例使用的时候，是不需要import导包
# 4、夹具函数不需要开头是test哦，和测试函数是完全两码事
# 5、经典场景，接口测试里，获取token值，写成夹具函数
# 6、yield关键字
# 7、夹具的最重要的作用是：传参、前置条件和后置条件

import pytest

# 成为夹具函数，需要使用@pytest.fixture()装饰器，默认的作用域是function级别（函数/类中方法）
# 每个测试用例执行都会执行夹具函数（前提是要传入，除非你用autouse参数）
@pytest.fixture(scope='function')
def get_token():
    print('前置：调用登录接口，拿到token值')
    token = '123456789'
    yield token  # 使用yield关键字代替return token
    # yield的作用：
    # (1) 同样具备返回值的作用
    # (2) 原理：当一个函数被指定到yield的时候，函数就返回了，有返回值了，但是函数没有真正结束（停止状态）
    # (3) 接下来会去做其他事情（调用这个get_token函数的函数），直到其他事情做完，重新返回get_token把yield关键字下面的内容执行完毕
    # pytest也是利用了这个特点，达到了后置条件函数的特性
    # (4) 如果你需要写后置条件，那么就把内容写在yield下面，常见的后置做什么？清理工作，比如：清理数据库里的数据，清理环境
    print('后置：调用pymysql库，清理了测试数据（把订单删除）')


# 夹具函数的参数化（使用夹具装饰器的params参数，特殊用法）
# ai提示词：pytest 夹具 如果传入参数 | pytest 夹具 如果参数化
@pytest.fixture(scope='function', params=[('手机1', 'abc123'), ('手机2', '123abc')])
def get_token_parameters(request):
    # get_token需要用到的测试数据的专属数据夹具，传给下面的业务夹具
    yield request.param

@pytest.fixture()
def get_token_with_param(get_token_parameters):
    mobile = get_token_parameters[0]
    pwd = get_token_parameters[1]
    print(f'使用了{mobile}和{pwd}进行登录，拿到token')
    token = '987654321'
    yield token