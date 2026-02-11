# pytest -vs "./06 pytest的skip和skipif根据条件跳过用例的装饰器的使用test.py"

import pytest

# @pytest.mark.skip(reason='无条件跳过')
# def test_case():
#     print('用例被执行了')


# 公式：@pytest.mark.skipif(条件布尔值表达式, reason='无条件跳过')
# 满足返回True则跳过

# 自动化测试实战中唯一的用处，标记不同的环境，比如有些界面自动化是MAC系统(darwin)的专属用例，
# 比如有些界面自动化是Windows系统(win32)的专属用例，那么加这个条件即可
# 导包 sys库
import sys
@pytest.mark.skipif(sys.platform=='win32', reason='满足了条件，跳过了')
def test_case():
    print('用例被执行了')
# 如果你是Mac操作系统，那么你要去判断是否是 win32
# 如果你是Windows操作系统，那么你要去判断是否是 darwin