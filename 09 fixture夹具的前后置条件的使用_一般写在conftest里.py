import pytest
@pytest.fixture(scope='class')
def pre_post_condition():
    print('触发了夹具的前置条件')
    yield # yield None
    print('触发了夹具的后置条件')