import pytest
def test_function():
    print('测试函数被执行了')

# pytest -vs "10 fixture夹具的autouse参数test.py"
# 使用autouse=True来实现（默认值是False）
@pytest.fixture(autouse=True)
def auto_use_fixture():
    print('不需要在测试方法入参夹具函数名称了，我会被自动调用')
    print('只适用于不需要上下游传参的夹具')