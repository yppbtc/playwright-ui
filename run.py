import os
import pytest

if __name__ == '__main__':
    # 运行测试用例
    pytest.main(['--alluredir', './reports'])
    # 生成测试报告
    os.system('allure generate ./reports -o ./allure_report --clean')
    # 启动报告服务（后台运行）
    os.system('start allure serve ./reports')
