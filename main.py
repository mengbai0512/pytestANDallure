# 也可以叫： run.py  runner.py  trigger.py

import pytest
# pytest.main()方法可以不入参，相当于在cmd窗口中执行pytest总命令且命令后面没有任何参数；
# 如果入参（必须是列表），相当于pytest命令后面追加了参数，公式如下：
# pytest.main(['参数1名称', '参数1的值(如果有)', '参数n名称', '参数n的值(如果有)'])
# pytest.main(['-v', './test_case','--alluredir', './allure_data', '--reruns', '3'])
# 等价于cmd命令窗口中输入命令：pytest -v ./test_case --alluredir ./allure_data --reruns 3

# pytest -vs -k "test_" --alluredir "./AllureData"

# pytest.main(['-vs', '-k', 'test_', '--alluredir', './AllureData'])

import os

pytest_cmd = 'pytest -vs -k "test_" --alluredir "./AllureData"'
os.system(pytest_cmd)
allure_cmd = 'allure generate "./AllureData" -o "./AllureReport" --clean'
os.system(allure_cmd)  # 就是模拟CMD窗口，执行CMD命令
