# pytest -vs "./07 parametrize装饰器做数据参数化test.py"
# 思考：如果我现在有一个自动化测试需求，我需要测试100个账号都能登录，
# 下面的这种方式合理吗？不合理，难道你手工加100个pytest用例吗？这个时候parametrize就大有妙用了
# parametrize 参数化
# pa-ra-me-tri-z

import pytest


class TestLogin:
    # def test_login_01(self):
    #     print('使用【账号1】进行登录')
    # def test_login_02(self):
    #     print('使用【账号2】进行登录')
    @pytest.mark.parametrize('account', ['账号1', '账号2'])
    def test_login(self, account):
        print(f'使用【{account}】进行登录')
    # 公式：@pytest.mark.parametrize('参数1', [参数1的值1【, 参数1的值n】])
    # 如果是多个值，它会自动生成多个测试函数，如果是100个，就是自动生产100个用例，不用你自己写了

