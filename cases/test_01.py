import pytest
@pytest.mark.low
def test_case():
    print('测试函数被执行了')
    assert 1 == 1

class TestCase:
    @pytest.mark.high
    def test_case_01(self):
        print('测试方法01被执行了')
        assert 1 == 1

    @pytest.mark.medium
    def test_case_02(self):
        print('测试方法02被执行了')
        assert 1 == 2  # 断言失败