import allure


@allure.feature('注册')
class TestAllure:
    @allure.title('填写正确的信息，注册成功')
    @allure.severity('critical')
    def test_case_1(self):
        print('测试用例1')

    @allure.title('必填项不填写，无法注册')  # 用例标题
    @allure.description('描述这条用例的测试目的')  # 测试目的
    @allure.severity('minor')  # 优先级
    def test_case_2(self):
        print('测试用例2')


# pip install allure-pytest
# CMD窗口：pytest -vs "./13 allure的装饰器test.py" --alluredir "./AllureData"

# allure命令
# generate 生成
# o = objective = 目的地
# CMD窗口：allure generate "./AllureData" -o "./AllureReport" --clean
# 成功以后会写一句：Report successfully generated to .\AllureReport
# index.html文件就是网站的首页文件


# (一) allure 装饰器
# 1. @allure.feature('功能的特性场景')：通常装饰于测试类(非敏捷项目可以不使用)
# 2. @allure.story('特性场景的故事点')：通常装饰于测试类(非敏捷项目可以不使用)
# 3. @allure.title('测试用例的标题')：通常装饰于测试用例(测试方法/测试函数)
# 4. @allure.description('测试用例的描述')：通常装饰于测试用例(测试方法/测试函数)

# (二) 优先级
"""
allure 装饰器：测试用例的严重性级别分为5个等级(不标记则默认是normal级)，从高到低如下：
1. @allure.severity('blocker')：阻塞缺陷
2. @allure.severity('critical')：严重缺陷
3. @allure.severity('normal')：一般缺陷
4. @allure.severity('minor')：次要缺陷
5. @allure.severity('trivial')：轻微缺陷
"""


# (三) 测试步骤的描述
@allure.title('冒烟测试用例01')
@allure.severity('critical')
def test_smoke_case_01():
    with allure.step('步骤1：注册'):
        print('1111')
        assert 1 == 1
    with allure.step('步骤2：下单'):
        print('2222')
        assert 1 == 1
    with allure.step('步骤3：支付'):
        print('所支付的订单编号：12345678')
        assert 1 == 2
    with allure.step('步骤4：退款'):
        assert 1 == 1  # 上面只要有一个报错，后续的步骤不再执行


# @allure.title('测试用例标题')
# @allure.severity('critial')  # normal | minor
# with allure.step('步骤描述')

# pytest -vs 里的s是什么作用？
# 在终端显示测试用例中的print语句
# 但是allure相反，如果你的pytest在执行的时候，带了s，你的print语句在终端可以显示，但是在allure报告里无法显示
# 所以，如果你想要print语句的内容在allue报告里显示，你在执行pytest的时候，不可以带s

def test_01_sss():
    print('演示-s在allure的的效果')
