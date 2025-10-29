import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time

class TestChatInput:

    @classmethod
    def setup_class(cls):
        global driver
        driver = webdriver.Chrome()
        driver.maximize_window()
        driver.implicitly_wait(10)

    @classmethod
    def teardown_class(cls):
        driver.quit()

    def test_chat_input_send_key(self):
        driver.get("https://baidu.com")

        chat_input = WebDriverWait(driver,15).until(
            EC.element_to_be_clickable((By.ID,"chat-textarea"))
        )
        test_content = "测试自动化输入内容"
        chat_input.send_keys(test_content)

        actual_content = chat_input.get_attribute("value")
        assert actual_content == test_content,f"输入失败！预期：{test_content},实际{actual_content}"


    def test_chat_send_button(self):
        send_btn = WebDriverWait(driver,15).until(
            EC.element_to_be_clickable((By.ID,"chat-submit-button"))
        )
        send_btn.click()
        time.sleep(2)


if __name__ == "__main__":
    pytest.main([
        "-v",
        "-s",
        "test_chat_input.py",
        "--html=test_chat_report.html"
    ])

