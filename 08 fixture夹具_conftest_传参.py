# 普通做法
# class TestApiOrder:
#     def get_token(self):
#         print('调用获取token接口（代表登录成功了）')
#         token = '123456789'
#         return token
#     def test_order_01(self):
#         my_token = self.get_token()
#         # print('调用获取token接口（代表登录成功了）')
#         print(f'my_token = {my_token}')
#         print('调用下单接口，提交订单了（正例）')
#     def test_order_02(self):
#         my_token = self.get_token()
#         # print('调用获取token接口（代表登录成功了）')
#         print(f'my_token = {my_token}')
#         print('调用下单接口，提交订单了（反例）')

# 使用夹具的高级做法
# 使用夹具传参以及前置的示例
# 用法很简单，直接把夹具函数名称，放入测试方法的参数里，也达到了前置条件的效果
# 在执行本用例之前，优先执行夹具函数，并且获取返回值，这个夹具函数名称自己会化身成返回值
# 在用例方法的作用域中使用这个返回值，就很简单了，直接使用这个名称即可
class TestApiOrder2:
    def test_order_01(self, get_token):
        print(f'获取到的token值是：{get_token}')
        print('调用下单接口，提交订单了（正例）')


class TestApiOrder3:
    def test_order_01(self, get_token_with_param):
        print(f'获取到的token值是：{get_token_with_param}')
        print('调用下单接口，提交订单了（正例）')
# pytest -vs "./08 fixture夹具_conftest_传参.py::TestApiOrder3"