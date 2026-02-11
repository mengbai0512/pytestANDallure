# 执行命令：pytest -vs "./05 pytest的前后置_test.py"
# (1) 前后置的作用域有5个级别，从小到大是：function函数级, class类级, method方法级, module模块级
# (2) 前置的关键字是 setup
# setup_function
# setup_class
# setup_method
# setup_module
# 后置的关键字是 teardown
# teardown_function
# teardown_class
# teardown_method
# teardown_module
# (3) 前后置都不是必须的，都可以不存在或单独存在
# (4) 前后置函数里一般不要写断言，我们的目标不是为了把它做成测试用例的

# 我们拿function函数级来举例，前后置都有的情况：
# 那么就是每个测试函数在执行前都会先执行setup_function这个前置函数
# 每个测试函数在执行完毕后都会去执行teardown_function这个后置函数
def setup_function():
    print('执行了：函数级前置条件')
def teardown_function():
    print('执行了：函数级后置条件')
def test_function():
    print('执行了：测试函数')
# 如果我运行，收集到的用例就一条test_function，
# 在执行前会先执行setup_function
# 在执行后会执行teardown_function
# 执行了：函数级前置条件
# 执行了：测试函数
# 执行了：函数级后置条件

# 执行命令：pytest -vs "./05 pytest的前后置_test.py"
# (1) 前后置的作用域有5个级别，从小到大是：function函数级, class类级, method方法级, module模块级
# (2) 前置的关键字是 setup
# setup_function
# setup_class
# setup_method
# setup_module
# 后置的关键字是 teardown
# teardown_function
# teardown_class
# teardown_method
# teardown_module
# (3) 前后置都不是必须的，都可以不存在或单独存在
# (4) 前后置函数里一般不要写断言，我们的目标不是为了把它做成测试用例的

# 【function级别】
# 我们拿function函数级来举例，前后置都有的情况：
# 那么就是每个测试函数在执行前都会先执行setup_function这个前置函数
# 每个测试函数在执行完毕后都会去执行teardown_function这个后置函数
# def setup_function():
#     print('执行了：函数级前置条件')
# def teardown_function():
#     print('执行了：函数级后置条件')
# def test_function():
#     print('执行了：测试函数')
# 如果我运行，收集到的用例就一条test_function，
# 在执行前会先执行setup_function
# 在执行后会执行teardown_function
# 执行了：函数级前置条件
# 执行了：测试函数
# 执行了：函数级后置条件

# 【class级别】
# 一个类在第一个测试方法被执行之前，会执行一次前置
# 一个类所有的测试方法被执行完毕后，会执行一次后置
# 写在类里，代表对本类进行生效
# class TestCase:
#     def setup_class(self):
#         print('类级别的前置条件被执行了')
#     def teardown_class(self):
#         print('类级别的后置条件被执行了')
#     def test_case_01(self):
#         print('测试类里的测试方法01被执行了')
#     def test_case_02(self):
#         print('测试类里的测试方法02被执行了')
# 类级别的前置条件被执行了
# 测试类里的测试方法01被执行了
# 测试类里的测试方法02被执行了
# 类级别的后置条件被执行了

# 【method级别】
# 每一个类中的测试方法被执行之前，会执行一次前置
# 每一个类中的测试方法被执行之后，会执行一次后置
# 写在类里
# class TestCase:
#     def setup_method(self):
#         print('方法级别的前置条件被执行了')
#     def teardown_method(self):
#         print('方法级别的后置条件被执行了')
#     def test_case_01(self):
#         print('测试类里的测试方法01被执行了')
#     def test_case_02(self):
#         print('测试类里的测试方法02被执行了')
# 方法级别的前置条件被执行了
# 测试类里的测试方法01被执行了
# 方法级别的后置条件被执行了

# 方法级别的前置条件被执行了
# 测试类里的测试方法02被执行了
# 方法级别的后置条件被执行了

# 【class级别+method级别】
# class TestCase:
#     def setup_class(self):
#             print('类级别的前置条件被执行了')
#     def teardown_class(self):
#             print('类级别的后置条件被执行了')
#     def setup_method(self):
#         print('方法级别的前置条件被执行了')
#     def teardown_method(self):
#         print('方法级别的后置条件被执行了')
#     def test_case_01(self):
#         print('测试类里的测试方法01被执行了')
#     def test_case_02(self):
#         print('测试类里的测试方法02被执行了')
# 类级别的前置条件被执行了

# 方法级别的前置条件被执行了
# 测试类里的测试方法01被执行了
# 方法级别的后置条件被执行了

# 方法级别的前置条件被执行了
# 测试类里的测试方法02被执行了
# 方法级别的后置条件被执行了

# 类级别的后置条件被执行了

# 【模块级】
# 模块级也是写成函数的
# 一个模块前置只执行一次，然后所有内容执行完毕后，最后执行一次后置
def setup_module():
    print('模块级前置被执行了')
def teardown_module():
    print('模块级后置被执行了')
def test_case():
    print('测试函数被执行了')