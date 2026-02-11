# 四、allure测试报告（图形化）
# 前置条件：安装JDK环境（要保证Java的JDK环境没有问题，使用java -version来查看，如果版本号打印了，就说明没问题）
# (1) 下载第三方库：https://repo.maven.apache.org/maven2/io/qameta/allure/allure-commandline/
# 备注：不一定要下载最新版本，最新版本可能和你的Python不兼容，因为现在外面企业主流Python是3.7，比较老
# 记得使用余老师给的allure包(2.13.2)和我们的Python3.7.1是绝配，就是牛奶+咖啡配比
# (2) 把allure第三方库配置到Windows系统环境变量中【系统变量->Path】，例如：D:\allure-2.13.2\bin
# 重新打开一个cmd窗口，使用命令：allure --version进行验证环境是否配置成功，如果出现版本号，例如：2.13.2 说明配置成功
# (3) 在CMD命令窗口中安装插件：pip install allure-pytest
# (4) 在项目工程目录下新建一个普通目录，建议命名：AllureData，
# 用于存放pytest自动化测试执行后产生的allure数据源文件(全是JSON格式的)，可以不用手动提前创建，即使目录不存在，执行pytest命令后会自动创建
# (5) 执行pytest命令时，如果需要生成Allure的测试报告，加上参数：--alluredir <Allure报告目录的路径>，例如：
# pytest -vs 测试脚本 --alluredir ./AllureData
# dir = directory = 目录
# (6) 执行pytest测试以后，会在指定的AllureData中生成多个json文件，这个就是未来启动Allure风格的HTML网页报告的数据源
